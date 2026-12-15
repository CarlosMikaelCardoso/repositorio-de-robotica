"""Filtro de Kalman 1D (estado = [posicao, velocidade]) para estimacao de trajetoria.

Demonstra a reducao de erro quadratico medio (RMSE) ao fundir um modelo cinematico
com medicoes ruidosas de um sensor de distancia ou GPS.
"""

from __future__ import annotations

from dataclasses import dataclass

import numpy as np


@dataclass
class FiltroKalman1D:
    dt: float
    ruido_processo: float = 0.05
    ruido_medicao: float = 0.65

    def __post_init__(self) -> None:
        self.x = np.zeros((2, 1), dtype=float)  # [posicao, velocidade]
        self.p = np.eye(2, dtype=float) * 5.0   # Covariancia inicial
        self.f = np.array([[1.0, self.dt], [0.0, 1.0]], dtype=float)
        self.h = np.array([[1.0, 0.0]], dtype=float)
        self.q = np.array(
            [
                [0.25 * (self.dt ** 4), 0.5 * (self.dt ** 3)],
                [0.5 * (self.dt ** 3), self.dt ** 2],
            ],
            dtype=float,
        ) * self.ruido_processo
        self.r = np.array([[self.ruido_medicao ** 2]], dtype=float)

    def predizer(self, aceleracao_controle: float = 0.0) -> float:
        b = np.array([[0.5 * (self.dt ** 2)], [self.dt]], dtype=float)
        self.x = self.f @ self.x + b * aceleracao_controle
        self.p = self.f @ self.p @ self.f.T + self.q
        return float(self.x[0, 0])

    def atualizar(self, medicao_posicao: float) -> float:
        z = np.array([[medicao_posicao]], dtype=float)
        inovacao = z - (self.h @ self.x)
        s = self.h @ self.p @ self.h.T + self.r
        ganho_k = self.p @ self.h.T @ np.linalg.inv(s)

        self.x = self.x + ganho_k @ inovacao
        identidade = np.eye(2, dtype=float)
        self.p = (identidade - ganho_k @ self.h) @ self.p
        return float(self.x[0, 0])


def simular_filtragem(passos: int = 120, dt: float = 0.1, seed: int = 42) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    kalman = FiltroKalman1D(dt=dt, ruido_processo=0.04, ruido_medicao=0.60)

    pos_real = 0.0
    vel_real = 1.2
    erros_brutos: list[float] = []
    erros_filtrados: list[float] = []

    for passo in range(passos):
        aceleracao = 0.15 if passo < 40 else (-0.10 if passo < 80 else 0.0)
        vel_real += aceleracao * dt
        pos_real += vel_real * dt

        medicao_ruidosa = pos_real + float(rng.normal(0.0, 0.60))
        kalman.predizer(aceleracao_controle=aceleracao)
        pos_estimada = kalman.atualizar(medicao_ruidosa)

        erros_brutos.append((medicao_ruidosa - pos_real) ** 2)
        erros_filtrados.append((pos_estimada - pos_real) ** 2)

    rmse_bruto = float(np.sqrt(np.mean(erros_brutos)))
    rmse_filtrado = float(np.sqrt(np.mean(erros_filtrados)))
    return rmse_bruto, rmse_filtrado


def main() -> None:
    rmse_bruto, rmse_filtrado = simular_filtragem()
    reducao = (1.0 - rmse_filtrado / rmse_bruto) * 100.0
    print(f"RMSE sensor bruto:     {rmse_bruto:.4f} m")
    print(f"RMSE Filtro de Kalman: {rmse_filtrado:.4f} m")
    print(f"Reducao de ruido:      {reducao:.1f}%")


if __name__ == "__main__":
    main()
