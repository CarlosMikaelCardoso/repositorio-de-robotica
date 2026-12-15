from glob import glob
from setuptools import find_packages, setup

package_name = "robo_navegacao"

setup(
    name=package_name,
    version="0.2.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
        (f"share/{package_name}/launch", glob("launch/*.launch.py")),
        (f"share/{package_name}/config", glob("config/*.yaml")),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Equipe de Robotica",
    maintainer_email="robotica@example.com",
    description="Pacote ROS 2 introdutorio para desvio de obstaculos e telemetria.",
    license="MIT",
    entry_points={
        "console_scripts": [
            "no_desvio_obstaculos = robo_navegacao.no_desvio_obstaculos:main",
            "no_telemetria = robo_navegacao.no_telemetria:main",
        ],
    },
)
