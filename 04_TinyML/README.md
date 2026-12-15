# 04 - TinyML (Machine Learning Embarcado)

Guias praticos, dataset de exemplo, pipeline de treinamento/quantizacao e firmwares de inferencia local para microcontroladores com restricoes de memoria e energia (ESP32 e Arduino Uno). Veja aulas de apoio em [VIDEOS_E_CURSOS.md](../VIDEOS_E_CURSOS.md).

## Estrutura do Modulo

| Pasta / Arquivo | Descricao |
| --- | --- |
| [guias/01_fluxo_edge_impulse.md](guias/01_fluxo_edge_impulse.md) | Passo a passo de coleta, extracao espectral (DSP), quantizacao INT8 e exportacao para Arduino/ESP32 |
| [guias/02_tensorflow_lite_micro.md](guias/02_tensorflow_lite_micro.md) | Conversao de modelos Keras para `.tflite`, geracao de array C e configuracao de Tensor Arena |
| [datasets/gestos_imu_sintetico.csv](datasets/gestos_imu_sintetico.csv) | Conjunto de dados rotulado com 6 features de acelerometro (3 classes de estado mecanico/gesto) |
| [treinamento/gerar_dataset_imu.py](treinamento/gerar_dataset_imu.py) | Script reprodutivel para geracao do dataset sintetico de IMU |
| [treinamento/treinar_e_exportar_mlp.py](treinamento/treinar_e_exportar_mlp.py) | Treina uma rede neural MLP (`6 -> 8 -> 3`) em NumPy e exporta `modelo_pesos.h` (Float32) |
| [treinamento/quantizar_int8_e_comparar.py](treinamento/quantizar_int8_e_comparar.py) | Aplica quantizacao simetrica INT8, compara tamanho/acuracia e exporta `modelo_int8.h` (`PROGMEM`) |
| [exemplos_esp32/classificador_gestos_esp32/](exemplos_esp32/classificador_gestos_esp32/README.md) | Firmware ESP32 (Float32) com medicao de latencia e inferencia via Serial |
| [exemplos_arduino_uno/classificador_imu_int8_uno/](exemplos_arduino_uno/classificador_imu_int8_uno/README.md) | Firmware Arduino Uno (INT8 + `PROGMEM`) rodando inferencia neural em 8 bits |

## Fluxo Ponta a Ponta Local

```bash
# 1. Gerar dataset IMU sintetico
python3 treinamento/gerar_dataset_imu.py

# 2. Treinar MLP Float32 (ESP32) e quantizar em INT8 (Arduino Uno)
python3 treinamento/treinar_e_exportar_mlp.py
python3 treinamento/quantizar_int8_e_comparar.py

# 3. Compilar ambos os firmwares
arduino-cli compile --fqbn esp32:esp32:esp32 exemplos_esp32/classificador_gestos_esp32
arduino-cli compile --fqbn arduino:avr:uno exemplos_arduino_uno/classificador_imu_int8_uno
```
