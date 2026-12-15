# 04 - TinyML (Machine Learning Embarcado)

Guias praticos, dataset de exemplo, pipeline de treinamento/exportacao e firmware de inferencia local para microcontroladores com restricoes de memoria e energia (ESP32 e Arduino).

## Estrutura do Modulo

| Pasta / Arquivo | Descricao |
| --- | --- |
| [guias/01_fluxo_edge_impulse.md](guias/01_fluxo_edge_impulse.md) | Passo a passo de coleta, extracao espectral (DSP), quantizacao INT8 e exportacao para Arduino/ESP32 |
| [guias/02_tensorflow_lite_micro.md](guias/02_tensorflow_lite_micro.md) | Conversao de modelos Keras para `.tflite`, geracao de array C e configuracao de Tensor Arena |
| [datasets/gestos_imu_sintetico.csv](datasets/gestos_imu_sintetico.csv) | Conjunto de dados rotulado com 6 features de acelerometro (3 classes de estado mecanico/gesto) |
| [treinamento/gerar_dataset_imu.py](treinamento/gerar_dataset_imu.py) | Script reprodutivel para geracao do dataset sintetico de IMU |
| [treinamento/treinar_e_exportar_mlp.py](treinamento/treinar_e_exportar_mlp.py) | Treina uma rede neural MLP (`6 -> 8 -> 3`) em NumPy e exporta o cabecalho C `modelo_pesos.h` |
| [exemplos_esp32/classificador_gestos_esp32/](exemplos_esp32/classificador_gestos_esp32/README.md) | Firmware ESP32 com inferencia embarcada, medicao de latencia em microssegundos e testes via Serial |

## Fluxo Ponta a Ponta Local

```bash
# 1. Gerar dataset IMU sintetico
python3 treinamento/gerar_dataset_imu.py

# 2. Treinar MLP e gerar o header C de pesos para o ESP32
python3 treinamento/treinar_e_exportar_mlp.py

# 3. Compilar firmware de inferencia para ESP32
arduino-cli compile --fqbn esp32:esp32:esp32 exemplos_esp32/classificador_gestos_esp32
```
