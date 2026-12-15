from setuptools import find_packages, setup

package_name = "robo_navegacao"

setup(
    name=package_name,
    version="0.1.0",
    packages=find_packages(exclude=["test"]),
    data_files=[
        ("share/ament_index/resource_index/packages", [f"resource/{package_name}"]),
        (f"share/{package_name}", ["package.xml"]),
    ],
    install_requires=["setuptools"],
    zip_safe=True,
    maintainer="Equipe de Robotica",
    maintainer_email="robotica@example.com",
    description="No ROS 2 introdutorio para desvio de obstaculos.",
    license="MIT",
    entry_points={
        "console_scripts": [
            "no_desvio_obstaculos = robo_navegacao.no_desvio_obstaculos:main",
        ],
    },
)
