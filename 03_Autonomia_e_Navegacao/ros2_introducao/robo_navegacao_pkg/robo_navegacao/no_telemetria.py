"""No ROS 2 de telemetria que monitora comandos de velocidade publicados em /cmd_vel."""

from __future__ import annotations

import sys
from dataclasses import dataclass


@dataclass
class ResumoTelemetria:
    mensagens: int = 0
    distancia_estimada_m: float = 0.0
    ultima_linear_x: float = 0.0
    ultima_angular_z: float = 0.0

    def registrar_comando(self, linear_x: float, angular_z: float, dt_s: float) -> None:
        self.mensagens += 1
        self.ultima_linear_x = linear_x
        self.ultima_angular_z = angular_z
        if dt_s > 0.0:
            self.distancia_estimada_m += abs(linear_x) * dt_s


def _executar_autoteste() -> None:
    resumo = ResumoTelemetria()
    resumo.registrar_comando(0.25, 0.0, 2.0)
    resumo.registrar_comando(0.0, 0.7, 1.0)
    assert resumo.mensagens == 2
    assert abs(resumo.distancia_estimada_m - 0.50) < 1e-6
    print("Autoteste do no de telemetria ROS 2 aprovado.")


def main(args: list[str] | None = None) -> None:
    if "--self-test" in sys.argv:
        _executar_autoteste()
        return

    try:
        import rclpy
        from geometry_msgs.msg import Twist
        from rclpy.node import Node
    except ImportError as exc:
        raise RuntimeError(
            "Bibliotecas ROS 2 (rclpy) nao encontradas. Execute com --self-test "
            "ou carregue o ambiente ROS 2."
        ) from exc

    class NoTelemetria(Node):
        def __init__(self) -> None:
            super().__init__("no_telemetria")
            self.declare_parameter("intervalo_relatorio_s", 2.0)
            intervalo = float(self.get_parameter("intervalo_relatorio_s").value)

            self._resumo = ResumoTelemetria()
            self._ultimo_instante = self.get_clock().now()
            self._sub = self.create_subscription(Twist, "/cmd_vel", self._ao_receber_cmd, 10)
            self._timer = self.create_timer(intervalo, self._imprimir_relatorio)

        def _ao_receber_cmd(self, msg: Twist) -> None:
            agora = self.get_clock().now()
            dt_s = (agora - self._ultimo_instante).nanoseconds / 1e9
            self._ultimo_instante = agora
            self._resumo.registrar_comando(msg.linear.x, msg.angular.z, dt_s)

        def _imprimir_relatorio(self) -> None:
            self.get_logger().info(
                f"Mensagens={self._resumo.mensagens} | "
                f"Distancia estimada={self._resumo.distancia_estimada_m:.2f} m | "
                f"Ultimo cmd=(v={self._resumo.ultima_linear_x:.2f}, w={self._resumo.ultima_angular_z:.2f})"
            )

    rclpy.init(args=args)
    no = NoTelemetria()
    try:
        rclpy.spin(no)
    finally:
        no.destroy_node()
        rclpy.shutdown()


if __name__ == "__main__":
    main()
