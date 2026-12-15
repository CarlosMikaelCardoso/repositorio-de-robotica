"""Treina uma MLP leve (6 -> 8 -> 3) em NumPy e exporta os pesos para C++ (ESP32).

O header gerado contem media/desvio padrao de normalizacao Z-score e matrizes
de pesos prontas para inferencia embarcada sem bibliotecas externas.
"""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path

import numpy as np

CLASSES: tuple[str, ...] = ("repouso", "vibracao_anomala", "inclinacao_brusca")


@dataclass(frozen=True)
class ModeloMLP:
    media: np.ndarray
    desvio: np.ndarray
    w1: np.ndarray
    b1: np.ndarray
    w2: np.ndarray
    b2: np.ndarray


def carregar_dataset(caminho_csv: Path) -> tuple[np.ndarray, np.ndarray]:
    if not caminho_csv.exists():
        raise FileNotFoundError(
            f"Dataset nao encontrado em {caminho_csv}. Execute gerar_dataset_imu.py primeiro."
        )

    features: list[list[float]] = []
    rotulos: list[int] = []
    with caminho_csv.open("r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            features.append(
                [
                    float(linha["ax_mean"]),
                    float(linha["ay_mean"]),
                    float(linha["az_mean"]),
                    float(linha["ax_std"]),
                    float(linha["ay_std"]),
                    float(linha["az_std"]),
                ]
            )
            rotulos.append(int(linha["label_id"]))

    return np.asarray(features, dtype=np.float32), np.asarray(rotulos, dtype=np.int64)


def _softmax(logits: np.ndarray) -> np.ndarray:
    estavel = logits - np.max(logits, axis=1, keepdims=True)
    exps = np.exp(estavel)
    return exps / np.sum(exps, axis=1, keepdims=True)


def prever(modelo: ModeloMLP, x: np.ndarray) -> np.ndarray:
    x_norm = (x - modelo.media) / modelo.desvio
    oculta = np.maximum(0.0, x_norm @ modelo.w1 + modelo.b1)
    logits = oculta @ modelo.w2 + modelo.b2
    return _softmax(logits)


def treinar_mlp(
    x_treino: np.ndarray,
    y_treino: np.ndarray,
    ocultos: int = 8,
    epocas: int = 400,
    taxa_aprendizado: float = 0.08,
    seed: int = 7,
) -> ModeloMLP:
    rng = np.random.default_rng(seed)
    n_amostras, n_entrada = x_treino.shape
    n_classes = len(CLASSES)

    media = np.mean(x_treino, axis=0)
    desvio = np.std(x_treino, axis=0) + 1e-6
    x_norm = (x_treino - media) / desvio

    w1 = rng.normal(0.0, np.sqrt(2.0 / n_entrada), size=(n_entrada, ocultos)).astype(np.float32)
    b1 = np.zeros(ocultos, dtype=np.float32)
    w2 = rng.normal(0.0, np.sqrt(2.0 / ocultos), size=(ocultos, n_classes)).astype(np.float32)
    b2 = np.zeros(n_classes, dtype=np.float32)

    y_onehot = np.eye(n_classes, dtype=np.float32)[y_treino]

    for _ in range(epocas):
        z1 = x_norm @ w1 + b1
        a1 = np.maximum(0.0, z1)
        probs = _softmax(a1 @ w2 + b2)

        dz2 = (probs - y_onehot) / n_amostras
        dw2 = a1.T @ dz2
        db2 = np.sum(dz2, axis=0)

        da1 = dz2 @ w2.T
        dz1 = da1 * (z1 > 0.0)
        dw1 = x_norm.T @ dz1
        db1 = np.sum(dz1, axis=0)

        w2 -= taxa_aprendizado * dw2
        b2 -= taxa_aprendizado * db2
        w1 -= taxa_aprendizado * dw1
        b1 -= taxa_aprendizado * db1

    return ModeloMLP(media=media, desvio=desvio, w1=w1, b1=b1, w2=w2, b2=b2)


def _formatar_vetor_c(nome: str, valores: np.ndarray) -> str:
    itens = ", ".join(f"{float(v):.6f}f" for v in valores)
    return f"const float {nome}[{len(valores)}] = {{{itens}}};"


def _formatar_matriz_c(nome: str, matriz: np.ndarray) -> str:
    linhas, colunas = matriz.shape
    corpo = ",\n  ".join(
        "{" + ", ".join(f"{float(v):.6f}f" for v in linha) + "}" for linha in matriz
    )
    return f"const float {nome}[{linhas}][{colunas}] = {{\n  {corpo}\n}};"


def exportar_header_cpp(modelo: ModeloMLP, caminho_header: Path) -> None:
    caminho_header.parent.mkdir(parents=True, exist_ok=True)
    n_entrada, n_ocultos = modelo.w1.shape
    n_classes = modelo.w2.shape[1]

    nomes_classes = ", ".join(f'"{c}"' for c in CLASSES)
    conteudo = f"""// Arquivo gerado automaticamente por treinamento/treinar_e_exportar_mlp.py
#ifndef MODELO_PESOS_H
#define MODELO_PESOS_H

constexpr int MODELO_NUM_ENTRADAS = {n_entrada};
constexpr int MODELO_NUM_OCULTOS = {n_ocultos};
constexpr int MODELO_NUM_CLASSES = {n_classes};

const char* const MODELO_CLASSES[MODELO_NUM_CLASSES] = {{{nomes_classes}}};

{_formatar_vetor_c("MODELO_MEDIA", modelo.media)}
{_formatar_vetor_c("MODELO_DESVIO", modelo.desvio)}

{_formatar_matriz_c("MODELO_W1", modelo.w1)}
{_formatar_vetor_c("MODELO_B1", modelo.b1)}

{_formatar_matriz_c("MODELO_W2", modelo.w2)}
{_formatar_vetor_c("MODELO_B2", modelo.b2)}

#endif  // MODELO_PESOS_H
"""
    caminho_header.write_text(conteudo, encoding="utf-8")


def main() -> None:
    raiz_modulo = Path(__file__).resolve().parent.parent
    caminho_csv = raiz_modulo / "datasets" / "gestos_imu_sintetico.csv"
    caminho_header = (
        raiz_modulo / "exemplos_esp32" / "classificador_gestos_esp32" / "modelo_pesos.h"
    )

    x, y = carregar_dataset(caminho_csv)
    corte = int(0.8 * len(x))
    x_treino, x_teste = x[:corte], x[corte:]
    y_treino, y_teste = y[:corte], y[corte:]

    modelo = treinar_mlp(x_treino, y_treino)
    preds_treino = np.argmax(prever(modelo, x_treino), axis=1)
    preds_teste = np.argmax(prever(modelo, x_teste), axis=1)

    acc_treino = float(np.mean(preds_treino == y_treino)) * 100.0
    acc_teste = float(np.mean(preds_teste == y_teste)) * 100.0

    exportar_header_cpp(modelo, caminho_header)
    print(f"Acuracia treino: {acc_treino:.2f}% | Acuracia teste: {acc_teste:.2f}%")
    print(f"Cabecalho C++ exportado em: {caminho_header}")


if __name__ == "__main__":
    main()
