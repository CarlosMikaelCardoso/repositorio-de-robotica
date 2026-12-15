# Repositorio de Robotica

Base de conhecimento, codigos-fonte, simulacoes, curadoria de aulas em video e referencias tecnicas para estudo progressivo em robotica, desde fundamentos de eletronica em simuladores ate controle autonomo, ROS 2 e Machine Learning embarcado (TinyML).

## Estrutura do Repositorio

| Modulo | Caminho | Conteudo Principal |
| --- | --- | --- |
| 01 | [01_Tinkercad_e_Simulacoes/](01_Tinkercad_e_Simulacoes/README.md) | Fundamentos de eletronica, PWM, ADC/I2C e 4 simulacoes prontas para Tinkercad e Wokwi |
| 02 | [02_Projetos_Simples/](02_Projetos_Simples/README.md) | 5 projetos praticos em Arduino (seguidor de linha, ultrassonico, servo, Bluetooth com failsafe e IMU MPU-6050) |
| 03 | [03_Autonomia_e_Navegacao/](03_Autonomia_e_Navegacao/README.md) | PID (C++ e Python), OpenCV, Campos Potenciais, A*, Filtro de Kalman 1D, cinematica diferencial e pacote ROS 2 completo |
| 04 | [04_TinyML/](04_TinyML/README.md) | Guias de Edge Impulse e TFLM, dataset IMU, pipeline Float32/INT8 e inferencia em ESP32 e Arduino Uno (`PROGMEM`) |
| 05 | [05_Artigos_e_Datasheets/](05_Artigos_e_Datasheets/README.md) | Fichas tecnicas de microcontroladores/sensores, datasheets oficiais e artigos cientificos em PDF |
| Videos | [VIDEOS_E_CURSOS.md](VIDEOS_E_CURSOS.md) | Curadoria de aulas e playlists verificadas no YouTube (PT-BR e EN) para todos os modulos |

## Trilha Recomendada de Estudo

```mermaid
flowchart LR
    M1["01 Tinkercad e Simulacoes"] --> M2["02 Projetos Simples"]
    M2 --> M3["03 Autonomia e Navegacao"]
    M2 --> M4["04 TinyML"]
    M3 --> M5["05 Artigos e Datasheets"]
    M4 --> M5
```

1. **Base eletrica e logica (`01_Tinkercad_e_Simulacoes`)**: revisar Lei de Ohm, pull-up/pull-down, PWM, Ponte H, ADC e I2C antes de energizar hardware fisico.
2. **Prototipagem fisica (`02_Projetos_Simples`)**: montar sensores digitais, analogicos, Bluetooth e IMU com Arduino Uno.
3. **Controle e percepcao (`03_Autonomia_e_Navegacao`)**: evoluir para controle PID, visao computacional, busca heuristica A*, Filtro de Kalman, cinematica diferencial e ROS 2.
4. **Inteligencia embarcada (`04_TinyML`)**: treinar modelos leves, aplicar quantizacao INT8 e executar inferencia em ESP32 e Arduino Uno.
5. **Consulta tecnica continua (`05_Artigos_e_Datasheets` e `VIDEOS_E_CURSOS.md`)**: validar pinagens, limites eletricos e fundamentos teoricos com datasheets, artigos e videoaulas.

## Pre-requisitos e Ferramentas

- **Simulacao online**: Tinkercad Circuits ou Wokwi (para arquivos `diagram.json`).
- **Compilacao embarcada**: Arduino IDE 2.x ou `arduino-cli` com cores `arduino:avr` e `esp32:esp32`.
- **Scripts de simulacao e ML**: Python 3.10+ com `numpy` (e opcionalmente `opencv-python` para scripts de visao computacional).
- **Navegacao robotica**: ROS 2 (Humble ou Jazzy) para execucao do pacote em `03_Autonomia_e_Navegacao/ros2_introducao/`.

## Validacao Rapida

Com `arduino-cli` e `python3` instalados, execute a partir da raiz do repositorio:

```bash
# Compilar sketches de exemplo
arduino-cli compile --fqbn arduino:avr:uno 02_Projetos_Simples/01_seguidor_de_linha
arduino-cli compile --fqbn arduino:avr:uno 04_TinyML/exemplos_arduino_uno/classificador_imu_int8_uno
arduino-cli compile --fqbn esp32:esp32:esp32 04_TinyML/exemplos_esp32/classificador_gestos_esp32

# Executar simulacoes de controle, planejamento e TinyML
python3 03_Autonomia_e_Navegacao/controle_pid/simulador_pid.py
python3 03_Autonomia_e_Navegacao/planejamento_e_mapeamento/planejador_astar_grid.py
python3 03_Autonomia_e_Navegacao/planejamento_e_mapeamento/filtro_kalman_1d.py
python3 04_TinyML/treinamento/quantizar_int8_e_comparar.py
```
