# Resumo Tecnico: Sensores, Drivers e Atuadores Classicos

Parametros eletricos, interfaces e cuidados praticos dos componentes mais utilizados nos modulos deste repositorio.

## 1. Sensor Ultrassonico HC-SR04

| Parametro | Valor |
| --- | --- |
| Tensao de operacao | 5,0 V DC |
| Corrente media | ~15 mA |
| Alcance efetivo | 2 cm a 400 cm |
| Angulo de medicao | ~15 graus |
| Pulso de disparo (`TRIG`) | Nivel `HIGH` por 10 us |
| Intervalo minimo entre leituras | 60 ms (evita interferencia de ecos anteriores) |

**Atencao com ESP32**: o pino `ECHO` entrega 5 V. Utilize divisor resistivo (1 kOhm + 2 kOhm) entre `ECHO` e o GPIO do ESP32.

## 2. Sensor Infravermelho Reflexivo TCRT5000

| Parametro | Valor |
| --- | --- |
| Tensao de operacao (modulo) | 3,3 V a 5,0 V |
| Distancia otima de deteccao | 2 mm a 12 mm |
| Saidas | `A0` (analogica) e `D0` (digital via comparador LM393) |

**Boas praticas**: isole lateralmente os sensores contra luz solar direta ou lampadas incandescentes, que emitem forte radiacao infravermelha.

## 3. IMU 6 Eixos MPU6050 (Acelerometro + Giroscopio)

| Parametro | Valor |
| --- | --- |
| Interface | I2C (ate 400 kHz) |
| Endereco I2C | `0x68` (`AD0 = LOW`) ou `0x69` (`AD0 = HIGH`) |
| Tensao de alimentacao | 3,3 V (modulos GY-521 possuem regulador para 5 V em VCC) |
| Escalas de acelerometro | `+/-2g`, `+/-4g`, `+/-8g`, `+/-16g` |
| Escalas de giroscopio | `+/-250`, `+/-500`, `+/-1000`, `+/-2000 graus/s` |

## 4. Drivers de Motor DC: L298N vs TB6612FNG

| Parametro | L298N (BJT) | TB6612FNG (MOSFET) |
| --- | --- | --- |
| Tensao de motor | 5 V a 35 V | 2,5 V a 13,5 V |
| Corrente continua por canal | Ate 2 A (com dissipador) | 1,2 A continuo (3,2 A pico) |
| Queda interna de tensao | Alta (~1,8 V a 2,5 V) | Muito baixa (~0,2 V a 0,5 V) |
| Eficiencia em baterias 2S | Moderada | Alta (recomendado para robos compactos) |

## 5. Micro Servomotor SG90

| Parametro | Valor |
| --- | --- |
| Tensao de operacao | 4,8 V a 6,0 V |
| Corrente em vazio / travado (stall) | ~100 mA / ate 650 mA |
| Frequencia do sinal PWM | 50 Hz (periodo 20 ms) |
| Largura de pulso tipica | ~544 us (0 graus) a ~2400 us (180 graus) |
| Torque aproximado (4,8 V) | 1,8 kg.cm |
