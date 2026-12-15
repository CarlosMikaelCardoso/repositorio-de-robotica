# Introducao ao ROS 2, Mapeamento (SLAM) e Navegacao (Nav2)

Guia conceitual e pacote de exemplo em Python (`rclpy`) para desvio reativo de obstaculos baseado em leituras de LiDAR (`/scan`) e publicacao de comandos de velocidade (`/cmd_vel`).

## Conceitos Fundamentais

- **Node (No)**: processo executavel responsavel por uma tarefa especifica (driver de sensor, localizacao, controle).
- **Topic (Topico)**: canal assincrono de publicacao/assinatura (ex.: `/scan` do tipo `sensor_msgs/msg/LaserScan` e `/cmd_vel` do tipo `geometry_msgs/msg/Twist`).
- **TF2**: arvore de transformacoes geometricas entre referenciais (`map -> odom -> base_link -> laser_frame`).
- **SLAM (Simultaneous Localization and Mapping)**: estima simultaneamente o mapa do ambiente e a pose do robo (pacote padrao: `slam_toolbox`).
- **Nav2**: pilha oficial de navegacao do ROS 2 composta por mapa de custos (costmap), planejador global, controlador local e comportamentos de recuperacao.

## Fluxo do Pacote de Exemplo

```mermaid
flowchart LR
    L["/scan (LaserScan)"] --> N["no_desvio_obstaculos"]
    N --> V["/cmd_vel (Twist)"]
```

## Compilacao e Execucao em Ambiente ROS 2

```bash
# A partir de um workspace ROS 2 contendo robo_navegacao_pkg em src/
colcon build --packages-select robo_navegacao
source install/setup.bash
ros2 run robo_navegacao no_desvio_obstaculos
```

## Comandos Uteis de Diagnostico ROS 2

```bash
ros2 node list
ros2 topic list
ros2 topic echo /cmd_vel
ros2 run rqt_graph rqt_graph
```

## Validacao da Logica sem ROS 2 Instalado

A regra de decisao do no foi desacoplada em uma funcao pura (`decidir_velocidade`), permitindo testar a logica diretamente com Python padrao:

```bash
python3 robo_navegacao_pkg/robo_navegacao/no_desvio_obstaculos.py --self-test
```
