"""Modelo de cinematica direta, cinematica inversa e odometria para robo diferencial."""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class ParametrosRoboDiferencial:
    raio_roda_m: float = 0.033
    distancia_entre_rodas_m: float = 0.160


@dataclass
class Pose2D:
    x: float = 0.0
    y: float = 0.0
    theta: float = 0.0


def cinematica_inversa(
    vel_linear_mps: float,
    vel_angular_rps: float,
    params: ParametrosRoboDiferencial,
) -> tuple[float, float]:
    """Converte comando (v, omega) em velocidades angulares (w_esq, w_dir) em rad/s."""
    meio_eixo = params.distancia_entre_rodas_m / 2.0
    v_esq = vel_linear_mps - (vel_angular_rps * meio_eixo)
    v_dir = vel_linear_mps + (vel_angular_rps * meio_eixo)
    return v_esq / params.raio_roda_m, v_dir / params.raio_roda_m


def cinematica_direta(
    w_esq_rps: float,
    w_dir_rps: float,
    params: ParametrosRoboDiferencial,
) -> tuple[float, float]:
    """Converte velocidades angulares das rodas em (v_linear, omega) do chassi."""
    v_esq = w_esq_rps * params.raio_roda_m
    v_dir = w_dir_rps * params.raio_roda_m
    vel_linear = 0.5 * (v_dir + v_esq)
    vel_angular = (v_dir - v_esq) / params.distancia_entre_rodas_m
    return vel_linear, vel_angular


def integrar_odometria(
    pose: Pose2D,
    w_esq_rps: float,
    w_dir_rps: float,
    dt: float,
    params: ParametrosRoboDiferencial,
) -> Pose2D:
    """Atualiza a pose 2D usando integracao no ponto medio (Runge-Kutta de 2a ordem)."""
    v, omega = cinematica_direta(w_esq_rps, w_dir_rps, params)
    theta_medio = pose.theta + 0.5 * omega * dt
    novo_x = pose.x + v * math.cos(theta_medio) * dt
    novo_y = pose.y + v * math.sin(theta_medio) * dt
    novo_theta = math.atan2(math.sin(pose.theta + omega * dt), math.cos(pose.theta + omega * dt))
    return Pose2D(x=novo_x, y=novo_y, theta=novo_theta)


def main() -> None:
    params = ParametrosRoboDiferencial()
    pose = Pose2D()
    dt = 0.05

    # Simula curva circular de raio R = v / omega = 0.30 / 0.50 = 0.60 m por meia volta
    w_esq, w_dir = cinematica_inversa(vel_linear_mps=0.30, vel_angular_rps=0.50, params=params)
    passos = int((math.pi / 0.50) / dt)
    for _ in range(passos):
        pose = integrar_odometria(pose, w_esq, w_dir, dt, params)

    print(f"Velocidades das rodas: w_esq={w_esq:.2f} rad/s | w_dir={w_dir:.2f} rad/s")
    print(
        f"Pose apos meia volta (esperado ~ x=0.00, y=1.20 m, theta=180 deg): "
        f"x={pose.x:.2f} m, y={pose.y:.2f} m, theta={math.degrees(pose.theta):.1f} deg"
    )


if __name__ == "__main__":
    main()
