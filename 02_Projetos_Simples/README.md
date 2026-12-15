# 02 - Projetos Simples

Projetos praticos iniciais em Arduino Uno com foco em integracao entre sensores, drivers de potencia, comunicacao sem fio e atuadores. Para tutoriais em video complementares, consulte [VIDEOS_E_CURSOS.md](../VIDEOS_E_CURSOS.md).

## Catalogo de Projetos

| Projeto | Sensores e Atuadores | Conceito Principal | Pasta |
| --- | --- | --- | --- |
| Seguidor de Linha Basico | 2x TCRT5000 + L298N + 2x Motores DC | Controle reativo diferencial (bang-bang) | [01_seguidor_de_linha/](01_seguidor_de_linha/README.md) |
| Robo de Desvio Ultrassonico | HC-SR04 + L298N + 2x Motores DC | Leitura com mediana e maquina de manobra | [02_robo_desvio_ultrassonico/](02_robo_desvio_ultrassonico/README.md) |
| Controle de Servo por Potenciometro | Potenciometro 10 kOhm + Servo SG90 | Leitura ADC com media movel e pulso PWM 50 Hz | [03_controle_servo_potenciometro/](03_controle_servo_potenciometro/README.md) |
| Robo Controlado por Bluetooth | HC-05 + L298N + 2x Motores DC | Protocolo UART (`SoftwareSerial`) com failsafe por timeout | [04_robo_controle_bluetooth_hc05/](04_robo_controle_bluetooth_hc05/README.md) |
| Leitura de IMU MPU-6050 via I2C | Modulo GY-521 (MPU-6050) | Registradores I2C via `Wire.h` e filtro complementar (`pitch/roll`) | [05_leitura_imu_mpu6050_i2c/](05_leitura_imu_mpu6050_i2c/README.md) |

## Recomendacoes de Montagem

- Utilize bateria dedicada (ex.: 2S Li-Ion 7,4 V ou suporte para 6x pilhas AA) para alimentar os motores no driver L298N.
- Interligue o terminal `GND` da bateria/driver ao pino `GND` do Arduino.
- Teste a direcao de rotacao de cada motor antes de colocar o chassi no chao; se algum motor girar invertido, troque os dois fios do motor na borneira do L298N ou inverta os pinos `IN` no codigo.
