# TinyML Quantizado (INT8) no Arduino Uno (ATmega328P)

Demonstracao de inferencia neural embarcada em um microcontrolador de 8 bits com apenas 2 KB de SRAM. Os pesos da MLP (`6 -> 8 -> 3`) sao quantizados em `int8_t` (reducao de 4x em relacao a `float32`) e armazenados na memoria Flash via `PROGMEM`.

## Geracao dos Pesos Quantizados

Execute a partir da pasta `04_TinyML/`:

```bash
python3 treinamento/gerar_dataset_imu.py
python3 treinamento/quantizar_int8_e_comparar.py
```

## Compilacao com `arduino-cli`

```bash
arduino-cli compile --fqbn arduino:avr:uno exemplos_arduino_uno/classificador_imu_int8_uno
```

## Comportamento Esperado (Monitor Serial 9600 bps)

O firmware em [classificador_imu_int8_uno.ino](classificador_imu_int8_uno.ino) carrega os pesos diretamente da Flash (`pgm_read_byte` / `pgm_read_float`), executa inferencia sobre tres vetores de teste (`repouso`, `vibracao_anomala`, `inclinacao_brusca`) e exibe a classe prevista junto a latencia em microssegundos.
