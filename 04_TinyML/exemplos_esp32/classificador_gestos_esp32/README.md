# Classificador de Estados de IMU no ESP32 (TinyML)

Firmware de inferencia embarcada para ESP32 que executa a rede neural MLP (`6 -> 8 -> 3`) treinada a partir de `datasets/gestos_imu_sintetico.csv`, classificando o estado do robo em `repouso`, `vibracao_anomala` ou `inclinacao_brusca`.

## Como Atualizar os Pesos do Modelo

Execute o script de treinamento na pasta `treinamento/` para regenerar [modelo_pesos.h](modelo_pesos.h):

```bash
python3 ../../treinamento/gerar_dataset_imu.py
python3 ../../treinamento/treinar_e_exportar_mlp.py
```

## Compilacao com `arduino-cli`

```bash
arduino-cli compile --fqbn esp32:esp32:esp32 .
```

## Teste via Monitor Serial (115200 bps)

Ao iniciar, o firmware executa tres amostras de verificacao interna exibindo classe prevista, confianca (Softmax) e latencia de inferencia em microssegundos. Em seguida, aceita seis valores decimais separados por virgula pela porta Serial no formato:

```text
ax_mean,ay_mean,az_mean,ax_std,ay_std,az_std
```

Exemplo de entrada manual para testar vibracao anomala:

```text
0.02,-0.01,0.95,0.40,0.36,0.44
```
