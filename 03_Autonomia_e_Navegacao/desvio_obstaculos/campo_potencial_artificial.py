"""Simulacao 2D de navegacao e desvio de obstaculos por Campo Potencial Artificial (APF)."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

import numpy as np


@dataclass(frozen=True)
class ObstaculoCircular:
    x: float
    y: float
    raio: float


@dataclass(frozen=True)
class ConfiguracaoAPF:
    k_atrativo: float = 1.2
    k_repulsivo: float = 1.8
    raio_influencia: float = 1.6
    passo_maximo: float = 0.15
    tolerancia_objetivo: float = 0.20
    max_iteracoes: int = 400


def calcular_forca_resultante(
    posicao: np.ndarray,
    objetivo: np.ndarray,
    obstaculos: Iterable[ObstaculoCircular],
    cfg: ConfiguracaoAPF,
) -> np.ndarray:
    """Computa a soma da forca atrativa ao objetivo e repulsivas dos obstaculos."""
    forca_atrativa = cfg.k_atrativo * (objetivo - posicao)
    forca_repulsiva = np.zeros(2, dtype=float)

    for obs in obstaculos:
        centro_obs = np.array([obs.x, obs.y], dtype=float)
        vetor = posicao - centro_obs
        distancia_centro = float(np.linalg.norm(vetor))
        distancia_superficie = max(1e-4, distancia_centro - obs.raio)

        if distancia_superficie >= cfg.raio_influencia:
            continue

        direcao = vetor / max(1e-6, distancia_centro)
        magnitude = (
            cfg.k_repulsivo
            * ((1.0 / distancia_superficie) - (1.0 / cfg.raio_influencia))
            / (distancia_superficie ** 2)
        )
        forca_repulsiva += magnitude * direcao

    return forca_atrativa + forca_repulsiva


def simular_trajetoria(
    inicio: tuple[float, float],
    objetivo: tuple[float, float],
    obstaculos: list[ObstaculoCircular],
    cfg: ConfiguracaoAPF = ConfiguracaoAPF(),
) -> tuple[list[np.ndarray], bool, float]:
    """Executa o deslocamento iterativo e retorna trajetoria, sucesso e menor folga."""
    posicao = np.array(inicio, dtype=float)
    alvo = np.array(objetivo, dtype=float)
    trajetoria = [posicao.copy()]
    menor_folga = float("inf")

    for _ in range(cfg.max_iteracoes):
        if float(np.linalg.norm(alvo - posicao)) <= cfg.tolerancia_objetivo:
            return trajetoria, True, menor_folga

        forca = calcular_forca_resultante(posicao, alvo, obstaculos, cfg)
        norma = float(np.linalg.norm(forca))
        if norma < 1e-6:
            break

        deslocamento = (forca / norma) * min(cfg.passo_maximo, norma * 0.1)
        posicao = posicao + deslocamento
        trajetoria.append(posicao.copy())

        for obs in obstaculos:
            folga = float(np.linalg.norm(posicao - np.array([obs.x, obs.y]))) - obs.raio
            menor_folga = min(menor_folga, folga)

    chegou = float(np.linalg.norm(alvo - posicao)) <= cfg.tolerancia_objetivo
    return trajetoria, chegou, menor_folga


def main() -> None:
    obstaculos = [
        ObstaculoCircular(x=2.8, y=2.6, raio=0.6),
        ObstaculoCircular(x=5.4, y=5.8, raio=0.7),
        ObstaculoCircular(x=7.2, y=6.5, raio=0.5),
    ]
    trajetoria, sucesso, menor_folga = simular_trajetoria(
        inicio=(0.0, 0.0),
        objetivo=(9.0, 9.0),
        obstaculos=obstaculos,
    )

    ponto_final = trajetoria[-1]
    print(f"Objetivo alcancado: {sucesso}")
    print(f"Passos executados: {len(trajetoria) - 1}")
    print(f"Posicao final: ({ponto_final[0]:.2f}, {ponto_final[1]:.2f})")
    print(f"Menor folga ate obstaculos: {menor_folga:.3f} m")


if __name__ == "__main__":
    main()
