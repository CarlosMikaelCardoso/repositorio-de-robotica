# 03 - Autonomia e Navegacao

Tecnicas de controle continuo, percepcao visual, estimacao de estado, planejamento global/local de trajetoria e middleware robotico para robos moveis autonomos. Veja aulas recomendadas em [VIDEOS_E_CURSOS.md](../VIDEOS_E_CURSOS.md).

## Submodulos

| Submodulo | Foco Tecnico | Principais Arquivos |
| --- | --- | --- |
| Controle PID | Malha fechada, anti-windup e sintonia de ganhos `Kp`, `Ki`, `Kd` | [README](controle_pid/README.md), [Sketch 5 sensores](controle_pid/pid_seguidor_linha/pid_seguidor_linha.ino), [Simulador Python](controle_pid/simulador_pid.py) |
| Visao Computacional | Segmentacao de faixa, ROI e calculo de erro lateral (OpenCV/NumPy) | [README](visao_computacional/README.md), [Detector de Linha](visao_computacional/detector_linha_opencv.py) |
| Desvio de Obstaculos | Planejamento local via Campo Potencial Artificial (APF) | [README](desvio_obstaculos/README.md), [Simulador APF](desvio_obstaculos/campo_potencial_artificial.py) |
| Planejamento e Mapeamento | Busca heuristica A*, Filtro de Kalman 1D e cinematica diferencial | [README](planejamento_e_mapeamento/README.md), [A*](planejamento_e_mapeamento/planejador_astar_grid.py), [Kalman 1D](planejamento_e_mapeamento/filtro_kalman_1d.py), [Cinematica](planejamento_e_mapeamento/cinematica_diferencial.py) |
| Introducao ao ROS 2 | Arquitetura de nos, `/scan`, `/cmd_vel`, launch, parametros YAML, SLAM e Nav2 | [README](ros2_introducao/README.md), [Desvio](ros2_introducao/robo_navegacao_pkg/robo_navegacao/no_desvio_obstaculos.py), [Telemetria](ros2_introducao/robo_navegacao_pkg/robo_navegacao/no_telemetria.py), [Launch](ros2_introducao/robo_navegacao_pkg/launch/navegacao.launch.py) |

## Arquitetura Tipica de um Robo Autonomo

```mermaid
flowchart LR
    S["Sensores (IR, LiDAR, Camera, IMU)"] --> P["Percepcao e Estimacao (OpenCV / Kalman / SLAM)"]
    P --> PL["Planejamento (A* / APF / Nav2)"]
    PL --> C["Controle e Cinematica (PID / Diferencial)"]
    C --> A["Atuadores (Motores / Ponte H)"]
```
