"""Arquivo de launch ROS 2 para iniciar desvio de obstaculos e telemetria."""

from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description() -> LaunchDescription:
    caminho_params = str(
        Path(get_package_share_directory("robo_navegacao")) / "config" / "parametros.yaml"
    )

    return LaunchDescription(
        [
            Node(
                package="robo_navegacao",
                executable="no_desvio_obstaculos",
                name="no_desvio_obstaculos",
                parameters=[caminho_params],
                output="screen",
            ),
            Node(
                package="robo_navegacao",
                executable="no_telemetria",
                name="no_telemetria",
                parameters=[caminho_params],
                output="screen",
            ),
        ]
    )
