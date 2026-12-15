"""Aplica quantizacao simetrica pos-treinamento (INT8) na MLP e exporta header PROGMEM.

Compara pegada de memoria e acuracia entre o modelo Float32 original e a versao
quantizada em int8 voltada para microcontroladores de 8 bits (Arduino Uno/Nano).
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import numpy as np

from treinar_e_exportar_mlp import CLASSES, ModeloMLP, carregar_dataset, prever, treinar_mlp


@dataclass(frozen=True)
class TensorQuantizado:
    valores_int8: np.ndarray
    escala: float


def quantizar_simetrico_int8(tensor: np.ndarray) -> TensorQuantizado:
    max_abs = float(np.max(np.abs(tensor)))
    escala = max(max_abs / 127.0, 1e-8)
    quantizado = np.clip(np.round(tensor / escala), -127, 127).astype(np.int8)
    return TensorQuantizado(valores_int8=quantizado, escala=escala)


def prever_com_pesos_int8(
    modelo: ModeloMLP,
    w1_q: TensorQuantizado,
    w2_q: TensorQuantizado,
    x: np.ndarray,
) -> np.ndarray:
    x_norm = (x - modelo.media) / modelo.desvio
    w1_rec = w1_q.valores_int8.astype(np.float32) * w1_q.escala
    w2_rec = w2_q.valores_int8.astype(np.float32) * w2_q.escala
    oculta = np.maximum(0.0, x_norm @ w1_rec + modelo.b1)
    logits = oculta @ w2_rec + modelo.b2
    return np.argmax(logits, axis=1)


def _formatar_vetor_float_progmem(nome: str, valores: np.ndarray) -> str:
    itens = ", ".join(f"{float(v):.6f}f" for v in valores)
    return f"const float {nome}[{len(valores)}] PROGMEM = {{{itens}}};"


def _formatar_matriz_int8_progmem(nome: str, matriz: np.ndarray) -> str:
    linhas, colunas = matriz.shape
    corpo = ",\n  ".join(
        "{" + ", ".join(str(int(v)) for v in linha) + "}" for linha in matriz
    )
    return f"const int8_t {nome}[{linhas}][{colunas}] PROGMEM = {{\n  {corpo}\n}};"


def exportar_header_int8_avr(
    modelo: ModeloMLP,
    w1_q: TensorQuantizado,
    w2_q: TensorQuantizado,
    caminho_header: Path,
) -> None:
    caminho_header.parent.mkdir(parents=True, exist_ok=True)
    n_entrada, n_ocultos = modelo.w1.shape
    n_classes = modelo.w2.shape[1]

    conteudo = f"""// Gerado automaticamente por treinamento/quantizar_int8_e_comparar.py
#ifndef MODELO_INT8_H
#define MODELO_INT8_H

#include <Arduino.h>
#include <avr/pgmspace.h>

const uint8_t INT8_NUM_ENTRADAS = {n_entrada};
const uint8_t INT8_NUM_OCULTOS = {n_ocultos};
const uint8_t INT8_NUM_CLASSES = {n_classes};

const float INT8_ESCALA_W1 = {w1_q.escala:.8f}f;
const float INT8_ESCALA_W2 = {w2_q.escala:.8f}f;

{_formatar_vetor_float_progmem("INT8_MEDIA", modelo.media)}
{_formatar_vetor_float_progmem("INT8_DESVIO", modelo.desvio)}

{_formatar_matriz_int8_progmem("INT8_W1", w1_q.valores_int8)}
{_formatar_vetor_float_progmem("INT8_B1", modelo.b1)}

{_formatar_matriz_int8_progmem("INT8_W2", w2_q.valores_int8)}
{_formatar_vetor_float_progmem("INT8_B2", modelo.b2)}

#endif  // MODELO_INT8_H
"""
    caminho_header.write_text(conteudo, encoding="utf-8")


def main() -> None:
    raiz_modulo = Path(__file__).resolve().parent.parent
    caminho_csv = raiz_modulo / "datasets" / "gestos_imu_sintetico.csv"
    caminho_header = (
        raiz_modulo / "exemplos_arduino_uno" / "classificador_imu_int8_uno" / "modelo_int8.h"
    )

    x, y = carregar_dataset(caminho_csv)
    corte = int(0.8 * len(x))
    x_treino, x_teste = x[:corte], x[corte:]
    y_treino, y_teste = y[:corte], y[corte:]

    modelo = treinar_mlp(x_treino, y_treino)
    w1_q = quantizar_simetrico_int8(modelo.w1)
    w2_q = quantizar_simetrico_int8(modelo.w2)

    acc_f32 = float(np.mean(np.argmax(prever(modelo, x_teste), axis=1) == y_teste)) * 100.0
    acc_i8 = float(np.mean(prever_com_pesos_int8(modelo, w1_q, w2_q, x_teste) == y_teste)) * 100.0

    bytes_f32 = modelo.w1.nbytes + modelo.w2.nbytes
    bytes_i8 = w1_q.valores_int8.nbytes + w2_q.valores_int8.nbytes

    exportar_header_int8_avr(modelo, w1_q, w2_q, caminho_header)
    print(f"Classes: {', '.join(CLASSES)}")
    print(f"Pesos Float32: {bytes_f32} bytes | Acuracia teste: {acc_f32:.2f}%")
    print(f"Pesos INT8:    {bytes_i8} bytes | Acuracia teste: {acc_i8:.2f}% (reducao {bytes_f32 / bytes_i8:.1f}x)")
    print(f"Header PROGMEM exportado em: {caminho_header}")


if __name__ == "__main__":
    main()
