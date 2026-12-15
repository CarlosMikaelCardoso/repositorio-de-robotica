# Projeto 05: Leitura de IMU MPU-6050 via I2C e Filtro Complementar

Leitura direta dos registradores do sensor inercial MPU-6050 utilizando apenas a biblioteca nativa `Wire.h` (sem dependencias externas) e fusao entre acelerometro e giroscopio via filtro complementar para estimativa estavel dos angulos de inclinacao (`pitch` e `roll`).

## Lista de Componentes (BOM)

| Qtd | Componente | Especificacao Sugerida |
| --- | --- | --- |
| 1 | Arduino Uno R3 | Microcontrolador principal |
| 1 | Modulo IMU GY-521 (MPU-6050) | Acelerometro 3 eixos + giroscopio 3 eixos |
| 4 | Jumpers | Conexao I2C e alimentacao |

## Mapa de Pinagem

| Pino MPU-6050 (GY-521) | Pino Arduino Uno | Observacao |
| --- | --- | --- |
| `VCC` | `5V` | O modulo GY-521 possui regulador 3,3 V integrado |
| `GND` | `GND` | Referencia comum |
| `SDA` | `A4` | Linha de dados I2C |
| `SCL` | `A5` | Linha de clock I2C |
| `AD0` | `GND` (ou livre) | Define endereco I2C `0x68` |

## Principio do Filtro Complementar

- O **acelerometro** nao acumula deriva (*drift*) ao longo do tempo, mas sofre ruido por vibracao mecanica.
- O **giroscopio** responde com suavidade a rotacoes rapidas, mas acumula erro de integracao ao longo do tempo.

O arquivo [05_leitura_imu_mpu6050_i2c.ino](05_leitura_imu_mpu6050_i2c.ino) combina ambos em cada passo `dt`:

```text
angulo = 0.96 * (angulo + taxa_giroscopio * dt) + 0.04 * angulo_acelerometro
```
