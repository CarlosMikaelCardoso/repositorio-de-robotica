# Repositorio de Robotica

Base de conhecimento, codigos-fonte, simulacoes e referencias tecnicas para estudo progressivo em robotica, desde fundamentos de eletronica em simuladores ate controle autonomo, ROS 2 e Machine Learning embarcado (TinyML).

## Estrutura do Repositorio

| Modulo | Caminho | Conteudo Principal |
| --- | --- | --- |
| 01 | [01_Tinkercad_e_Simulacoes/](01_Tinkercad_e_Simulacoes/README.md) | Fundamentos de eletronica, esquemas de ligacao, circuitos virtuais e simulacoes para Tinkercad e Wokwi |
| 02 | [02_Projetos_Simples/](02_Projetos_Simples/README.md) | Projetos praticos iniciais com Arduino (seguidor de linha, desvio ultrassonico, atuadores), listas de materiais e codigos comentados |
| 03 | [03_Autonomia_e_Navegacao/](03_Autonomia_e_Navegacao/README.md) | Controlador PID (C++ e simulacao Python), visao computacional com OpenCV, campos potenciais e pacote introdutorio de ROS 2 |
| 04 | [04_TinyML/](04_TinyML/README.md) | Guias de Edge Impulse e TensorFlow Lite Micro, dataset sintetico de IMU, pipeline de treinamento e inferencia embarcada em ESP32 |
| 05 | [05_Artigos_e_Datasheets/](05_Artigos_e_Datasheets/README.md) | Fichas tecnicas de microcontroladores, sensores e drivers, curadoria de artigos cientificos e PDFs de acesso aberto |

## Trilha Recomendada de Estudo

```mermaid
flowchart LR
    M1["01 Tinkercad e Simulacoes"] --> M2["02 Projetos Simples"]
    M2 --> M3["03 Autonomia e Navegacao"]
    M2 --> M4["04 TinyML"]
    M3 --> M5["05 Artigos e Datasheets"]
    M4 --> M5
```

1. **Base eletrica e logica (`01_Tinkercad_e_Simulacoes`)**: revisar Lei de Ohm, resistores pull-up/pull-down, PWM e Ponte H antes de energizar hardware fisico.
2. **Prototipagem fisica (`02_Projetos_Simples`)**: montar sensores digitais/analogicos e acionamento de motores com Arduino Uno.
3. **Controle e percepcao (`03_Autonomia_e_Navegacao`)**: evoluir de logica discreta para controle continuo (PID), processamento de imagem (OpenCV) e arquitetura distribuida com ROS 2.
4. **Inteligencia embarcada (`04_TinyML`)**: treinar modelos leves a partir de dados de sensores e executar inferencia em microcontroladores como ESP32.
5. **Consulta tecnica continua (`05_Artigos_e_Datasheets`)**: validar pinagens, limites de corrente/tensao e fundamentos matematicos nos datasheets e artigos de referencia.

## Pre-requisitos e Ferramentas

- **Simulacao online**: Tinkercad Circuits ou Wokwi (para arquivos `diagram.json`).
- **Compilacao embarcada**: Arduino IDE 2.x ou `arduino-cli` com cores `arduino:avr` e `esp32:esp32`.
- **Scripts de simulacao e ML**: Python 3.10+ com `numpy` (e opcionalmente `opencv-python` para scripts de visao computacional).
- **Navegacao robotica**: ROS 2 (Humble ou Jazzy) para execucao do pacote em `03_Autonomia_e_Navegacao/ros2_introducao/`.

## Validacao Rapida

Com `arduino-cli` e `python3` instalados, e possivel verificar compilacao e simulacoes diretamente pelo terminal a partir da raiz do repositorio:

```bash
# Compilar sketch de exemplo para Arduino Uno
arduino-cli compile --fqbn arduino:avr:uno 02_Projetos_Simples/01_seguidor_de_linha

# Executar simulacao de controlador PID
python3 03_Autonomia_e_Navegacao/controle_pid/simulador_pid.py

# Gerar dataset IMU e treinar modelo embarcado
python3 04_TinyML/treinamento/gerar_dataset_imu.py
python3 04_TinyML/treinamento/treinar_e_exportar_mlp.py
```
