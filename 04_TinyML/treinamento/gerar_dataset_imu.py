"""Gera um dataset sintetico e reproduzivel de features de IMU (acelerometro 3 eixos).

Classes simuladas (aplicaveis a monitoramento de robo movel ou braco robotico):
- 0 (repouso): aceleracao concentrada em az ~ 1.0 g, baixa variancia.
- 1 (vibracao_anomala): alta variancia em ax/ay/az (desbalanceamento ou atrito).
- 2 (inclinacao_brusca): componente gravitacional deslocada para ax/ay.
"""

from __future__ import annotations

import csv
from pathlib import Path

import numpy as np

CLASSES: tuple[str, ...] = ("repouso", "vibracao_anomala", "inclinacao_brusca")
COLUNAS: tuple[str, ...] = (
    "ax_mean",
    "ay_mean",
    "az_mean",
    "ax_std",
    "ay_std",
    "az_std",
    "label_id",
    "label_name",
)


def gerar_amostras_por_classe(
    rng: np.random.Generator, amostras_por_classe: int = 120
) -> list[tuple[float, float, float, float, float, float, int, str]]:
    """Retorna registros sinteticos balanceados para as tres classes de IMU."""
    registros: list[tuple[float, float, float, float, float, float, int, str]] = []

    # Classe 0: repouso estavel
    for _ in range(amostras_por_classe):
        ax_m = float(rng.normal(0.00, 0.04))
        ay_m = float(rng.normal(0.00, 0.04))
        az_m = float(rng.normal(1.00, 0.05))
        ax_s = float(np.clip(rng.normal(0.03, 0.015), 0.005, 0.15))
        ay_s = float(np.clip(rng.normal(0.03, 0.015), 0.005, 0.15))
        az_s = float(np.clip(rng.normal(0.04, 0.015), 0.005, 0.15))
        registros.append((ax_m, ay_m, az_m, ax_s, ay_s, az_s, 0, CLASSES[0]))

    # Classe 1: vibracao anomala (media proxima do repouso, desvio padrao elevado)
    for _ in range(amostras_por_classe):
        ax_m = float(rng.normal(0.02, 0.09))
        ay_m = float(rng.normal(-0.02, 0.09))
        az_m = float(rng.normal(0.96, 0.10))
        ax_s = float(np.clip(rng.normal(0.38, 0.08), 0.18, 0.80))
        ay_s = float(np.clip(rng.normal(0.35, 0.08), 0.18, 0.80))
        az_s = float(np.clip(rng.normal(0.42, 0.09), 0.20, 0.85))
        registros.append((ax_m, ay_m, az_m, ax_s, ay_s, az_s, 1, CLASSES[1]))

    # Classe 2: inclinacao brusca / tombamento parcial
    for _ in range(amostras_por_classe):
        sinal = 1.0 if rng.random() > 0.5 else -1.0
        ax_m = float(rng.normal(sinal * 0.72, 0.12))
        ay_m = float(rng.normal(rng.choice([-0.45, 0.45]), 0.12))
        az_m = float(rng.normal(0.42, 0.12))
        ax_s = float(np.clip(rng.normal(0.11, 0.04), 0.02, 0.25))
        ay_s = float(np.clip(rng.normal(0.11, 0.04), 0.02, 0.25))
        az_s = float(np.clip(rng.normal(0.12, 0.04), 0.02, 0.25))
        registros.append((ax_m, ay_m, az_m, ax_s, ay_s, az_s, 2, CLASSES[2]))

    rng.shuffle(registros)
    return registros


def salvar_csv(caminho_saida: Path, registros: list[tuple]) -> None:
    caminho_saida.parent.mkdir(parents=True, exist_ok=True)
    with caminho_saida.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(COLUNAS)
        for linha in registros:
            escritor.writerow([f"{v:.5f}" if isinstance(v, float) else v for v in linha])


def main() -> None:
    raiz_modulo = Path(__file__).resolve().parent.parent
    caminho_csv = raiz_modulo / "datasets" / "gestos_imu_sintetico.csv"

    rng = np.random.default_rng(seed=42)
    registros = gerar_amostras_por_classe(rng, amostras_por_classe=120)
    salvar_csv(caminho_csv, registros)
    print(f"Dataset gerado com {len(registros)} amostras em: {caminho_csv}")


if __name__ == "__main__":
    main()
