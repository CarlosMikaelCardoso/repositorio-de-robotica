# Introducao ao ROS 2, Mapeamento (SLAM) e Navegacao (Nav2)

Guia conceitual e pacote de exemplo em Python (`rclpy`) com dois nos (`no_desvio_obstaculos` e `no_telemetria`), arquivo de parametros YAML e arquivo de launch para navegacao reativa baseada em leituras de LiDAR (`/scan`) e comandos de velocidade (`/cmd_vel`).

## Conceitos Fundamentais

- **Node (No)**: processo executavel responsavel por uma tarefa especifica (driver de sensor, localizacao, controle, telemetria).
- **Topic (Topico)**: canal assincrono de publicacao/assinatura (ex.: `/scan` do tipo `sensor_msgs/msg/LaserScan` e `/cmd_vel` do tipo `geometry_msgs/msg/Twist`).
- **Launch e Parametros**: arquivos `.launch.py` e `.yaml` permitem subir varios nos configurados sem alterar codigo-fonte.
- **TF2**: arvore de transformacoes geometricas entre referenciais (`map -> odom -> base_link -> laser_frame`).
- **SLAM (Simultaneous Localization and Mapping)**: estima simultaneamente o mapa do ambiente e a pose do robo (pacote padrao: `slam_toolbox`).
- **Nav2**: pilha oficial de navegacao do ROS 2 composta por mapa de custos (costmap), planejador global, controlador local e comportamentos de recuperacao.

## Fluxo do Pacote de Exemplo

```mermaid
flowchart LR
    L["/scan (LaserScan)"] --> N["no_desvio_obstaculos"]
    N --> V["/cmd_vel (Twist)"]
    V --> T["no_telemetria"]
```

## Compilacao e Execucao em Ambiente ROS 2

```bash
# A partir de um workspace ROS 2 contendo robo_navegacao_pkg em src/
colcon build --packages-select robo_navegacao
source install/setup.bash

# Iniciar ambos os nos com parametros de config/parametros.yaml
ros2 launch robo_navegacao navegacao.launch.py
```

## Comandos Uteis de Diagnostico ROS 2

```bash
ros2 node list
ros2 topic list
ros2 topic echo /cmd_vel
ros2 param list
ros2 run rqt_graph rqt_graph
```

## Validacao da Logica sem ROS 2 Instalado

As regras de negocio de ambos os nos foram desacopladas em classes e funcoes puras, permitindo testes unitarios diretos com Python padrao:

```bash
python3 robo_navegacao_pkg/robo_navegacao/no_desvio_obstaculos.py --self-test
python3 robo_navegacao_pkg/robo_navegacao/no_telemetria.py --self-test
```
