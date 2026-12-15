"""Simulador de controlador PID em tempo discreto para uma planta de 2a ordem.

Permite avaliar overshoot, tempo de acomodacao e erro em regime permanente
antes de transferir os conceitos de sintonia para hardware fisico.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from typing import NamedTuple


class MetricasResposta(NamedTuple):
    overshoot_percentual: float
    tempo_acomodacao_s: float | None
    erro_estacionario: float
    valor_final: float


@dataclass
class ControladorPID:
    kp: float
    ki: float
    kd: float
    limite_saida: float = 100.0
    limite_integral: float = 50.0
    _integral: float = 0.0
    _erro_anterior: float = 0.0
    _inicializado: bool = False

    def calcular(self, setpoint: float, medicao: float, dt: float) -> float:
        if dt <= 0.0:
            raise ValueError("O passo de tempo dt deve ser estritamente positivo.")

        erro = setpoint - medicao
        self._integral = max(
            -self.limite_integral,
            min(self.limite_integral, self._integral + erro * dt),
        )

        derivada = 0.0 if not self._inicializado else (erro - self._erro_anterior) / dt
        self._erro_anterior = erro
        self._inicializado = True

        saida_bruta = (self.kp * erro) + (self.ki * self._integral) + (self.kd * derivada)
        return max(-self.limite_saida, min(self.limite_saida, saida_bruta))


def simular_sistema_segunda_ordem(
    controlador: ControladorPID,
    setpoint: float = 1.0,
    duracao_s: float = 6.0,
    dt: float = 0.01,
    massa: float = 1.0,
    amortecimento: float = 1.2,
    rigidez: float = 2.0,
) -> tuple[list[float], list[float], MetricasResposta]:
    """Simula planta m*x'' + b*x' + k*x = u(t) via integracao de Euler semi-implicita."""
    passos = int(duracao_s / dt)
    tempos: list[float] = []
    posicoes: list[float] = []

    posicao = 0.0
    velocidade = 0.0

    for passo in range(passos):
        tempo = passo * dt
        forca_controle = controlador.calcular(setpoint, posicao, dt)
        aceleracao = (forca_controle - amortecimento * velocidade - rigidez * posicao) / massa

        velocidade += aceleracao * dt
        posicao += velocidade * dt

        tempos.append(tempo)
        posicoes.append(posicao)

    pico = max(posicoes)
    overshoot = max(0.0, ((pico - setpoint) / abs(setpoint)) * 100.0) if setpoint != 0 else 0.0
    banda = 0.02 * abs(setpoint)

    tempo_acomodacao: float | None = None
    for idx in range(len(posicoes) - 1, -1, -1):
        if abs(posicoes[idx] - setpoint) > banda:
            if idx + 1 < len(tempos):
                tempo_acomodacao = tempos[idx + 1]
            break
    else:
        tempo_acomodacao = 0.0

    metricas = MetricasResposta(
        overshoot_percentual=overshoot,
        tempo_acomodacao_s=tempo_acomodacao,
        erro_estacionario=abs(setpoint - posicoes[-1]),
        valor_final=posicoes[-1],
    )
    return tempos, posicoes, metricas


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Simulador de resposta ao degrau com PID.")
    parser.add_argument("--kp", type=float, default=28.0, help="Ganho proporcional")
    parser.add_argument("--ki", type=float, default=12.0, help="Ganho integral")
    parser.add_argument("--kd", type=float, default=8.5, help="Ganho derivativo")
    parser.add_argument("--setpoint", type=float, default=1.0, help="Referencia desejada")
    parser.add_argument("--duracao", type=float, default=6.0, help="Duracao em segundos")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()
    pid = ControladorPID(kp=args.kp, ki=args.ki, kd=args.kd)
    _, _, metricas = simular_sistema_segunda_ordem(
        pid, setpoint=args.setpoint, duracao_s=args.duracao
    )

    acomodacao_txt = (
        f"{metricas.tempo_acomodacao_s:.2f} s"
        if metricas.tempo_acomodacao_s is not None
        else "nao acomodou dentro da janela"
    )
    print(f"Ganhos: Kp={args.kp}, Ki={args.ki}, Kd={args.kd}")
    print(f"Valor final: {metricas.valor_final:.4f} (setpoint={args.setpoint:.4f})")
    print(f"Erro estacionario: {metricas.erro_estacionario:.4f}")
    print(f"Overshoot: {metricas.overshoot_percentual:.2f}%")
    print(f"Tempo de acomodacao (banda 2%): {acomodacao_txt}")


if __name__ == "__main__":
    main()
