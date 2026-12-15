"""No ROS 2 para desvio reativo de obstaculos a partir de leituras de LaserScan.

A logica de decisao (decidir_velocidade) e pura e independente de rclpy para
facilitar testes unitarios fora de um ambiente ROS 2.
"""

from __future__ import annotations

import math
import sys
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class ComandoVelocidade:
    linear_x: float
    angular_z: float


def _menor_distancia_valida(leituras: Sequence[float], padrao: float = 10.0) -> float:
    validas = [d for d in leituras if math.isfinite(d) and d > 0.0]
    return min(validas) if validas else padrao


def decidir_velocidade(
    faixa_esquerda: Sequence[float],
    faixa_frontal: Sequence[float],
    faixa_direita: Sequence[float],
    distancia_segura_m: float = 0.55,
    vel_linear_mps: float = 0.22,
    vel_angular_rps: float = 0.70,
) -> ComandoVelocidade:
    """Retorna velocidades linear e angular com base nos setores do LiDAR."""
    dist_frontal = _menor_distancia_valida(faixa_frontal)
    if dist_frontal >= distancia_segura_m:
        return ComandoVelocidade(linear_x=vel_linear_mps, angular_z=0.0)

    dist_esquerda = _menor_distancia_valida(faixa_esquerda)
    dist_direita = _menor_distancia_valida(faixa_direita)

    # Gira na direcao do setor com maior espaco livre (convencao ROS: +Z = esquerda)
    direcao_giro = vel_angular_rps if dist_esquerda >= dist_direita else -vel_angular_rps
    return ComandoVelocidade(linear_x=0.0, angular_z=direcao_giro)


def _executar_autoteste() -> None:
    livre = decidir_velocidade([2.0], [1.8], [2.0])
    assert livre.linear_x > 0.0 and livre.angular_z == 0.0, "Esperava avanco livre"

    bloqueio_dir = decidir_velocidade([1.5], [0.30], [0.40])
    assert bloqueio_dir.linear_x == 0.0 and bloqueio_dir.angular_z > 0.0, "Esperava giro a esquerda"

    bloqueio_esq = decidir_velocidade([0.35], [0.25], [1.9])
    assert bloqueio_esq.linear_x == 0.0 and bloqueio_esq.angular_z < 0.0, "Esperava giro a direita"

    print("Autoteste da logica de desvio ROS 2 aprovado (3/3 cenarios).")


def main(args: list[str] | None = None) -> None:
    if "--self-test" in sys.argv:
        _executar_autoteste()
        return

    try:
        import rclpy
        from geometry_msgs.msg import Twist
        from rclpy.node import Node
        from sensor_msgs.msg import LaserScan
    except ImportError as exc:
        raise RuntimeError(
            "Bibliotecas ROS 2 (rclpy) nao encontradas neste ambiente. "
            "Execute 'source /opt/ros/<distro>/setup.bash' ou rode com --self-test."
        ) from exc

    class NoDesvioObstaculos(Node):
        def __init__(self) -> None:
            super().__init__("no_desvio_obstaculos")
            self._pub_cmd = self.create_publisher(Twist, "/cmd_vel", 10)
            self._sub_scan = self.create_subscription(LaserScan, "/scan", self._ao_receber_scan, 10)
            self.get_logger().info("No de desvio de obstaculos inicializado.")

        def _ao_receber_scan(self, msg: LaserScan) -> None:
            total = len(msg.ranges)
            if total < 3:
                return

            terco = total // 3
            direita = msg.ranges[:terco]
            frente = msg.ranges[terco : 2 * terco]
            esquerda = msg.ranges[2 * terco :]

            cmd = decidir_velocidade(esquerda, frente, direita)
            twist = Twist()
            twist.linear.x = cmd.linear_x
            twist.angular.z = cmd.angular_z
            self._pub_cmd.publish(twist)

    rclpy.init(args=args)
    no = NoDesvioObstaculos()
    try:
        rclpy.spin(no)
    finally:
        no.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
