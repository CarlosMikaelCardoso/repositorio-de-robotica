# 03 - Autonomia e Navegacao

Tecnicas de controle continuo, percepcao visual, planejamento local de trajetoria e middleware robotico para robos moveis autonomos.

## Submodulos

| Submodulo | Foco Tecnico | Principais Arquivos |
| --- | --- | --- |
| Controle PID | Malha fechada, anti-windup e sintonia de ganhos `Kp`, `Ki`, `Kd` | [README](controle_pid/README.md), [Sketch 5 sensores](controle_pid/pid_seguidor_linha/pid_seguidor_linha.ino), [Simulador Python](controle_pid/simulador_pid.py) |
| Visao Computacional | Segmentacao de faixa, ROI e calculo de erro lateral (OpenCV/NumPy) | [README](visao_computacional/README.md), [Detector de Linha](visao_computacional/detector_linha_opencv.py) |
| Desvio de Obstaculos | Planejamento local via Campo Potencial Artificial (APF) | [README](desvio_obstaculos/README.md), [Simulador APF](desvio_obstaculos/campo_potencial_artificial.py) |
| Introducao ao ROS 2 | Arquitetura de nos, topicos (`/scan`, `/cmd_vel`), SLAM e Nav2 | [README](ros2_introducao/README.md), [Pacote ROS 2](ros2_introducao/robo_navegacao_pkg/robo_navegacao/no_desvio_obstaculos.py) |

## Arquitetura Tipica de um Robo Autonomo

```mermaid
flowchart LR
    S["Sensores (IR, LiDAR, Camera, IMU)"] --> P["Percepcao e Estimacao (OpenCV / SLAM)"]
    P --> PL["Planejamento (APF / Nav2)"]
    PL --> C["Controle de Baixo Nivel (PID)"]
    C --> A["Atuadores (Motores / Ponte H)"]
```
