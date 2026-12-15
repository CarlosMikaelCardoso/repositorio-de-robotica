# Sensores Analogicos (ADC), Comunicacao Serial e I2C

Conceitos essenciais para leitura de grandezas continuas (luz, temperatura, tensao de bateria) e troca de dados com computadores ou sensores digitais inteligentes.

## 1. Conversor Analogico-Digital (ADC)

Microcontroladores convertem tensoes continuas em numeros inteiros atraves do ADC:

```text
Valor_ADC = (V_entrada / V_ref) * (2^resolucao - 1)
```

| Placa | Resolucao | Faixa ADC | Tensao de Referencia (`V_ref`) | Passo por Bit |
| --- | --- | --- | --- | --- |
| Arduino Uno | 10 bits | `0..1023` | `5,0 V` | `~4,88 mV` |
| ESP32 | 12 bits | `0..4095` | `3,3 V` | `~0,81 mV` |

### Leitura de Sensores Resistivos (LDR e Termistor NTC)

Um fotoresistor (LDR) varia sua resistencia conforme a luminosidade. Como o ADC mede **tensao** (e nao resistencia), monta-se um divisor resistivo com um resistor fixo de `10 kOhm`:

```text
5V ---[ LDR ]---+--- Pino A0
                |
            [ 10 kOhm ]
                |
               GND
```

Quanto maior a luz incidente, menor a resistencia do LDR e maior a tensao lida em `A0`.

## 2. Comunicacao Serial (UART)

A interface UART conecta o microcontrolador ao computador (via conversor USB-Serial) ou a modulos como Bluetooth HC-05 e GPS.

- Utilize a mesma taxa de transmissao (*baud rate*) nos dois lados (ex.: `9600` ou `115200` bps).
- Prefira leitura nao bloqueante com `if (Serial.available() > 0)` para nao travar o laco de controle do robo.
- Evite imprimir textos longos dentro de malhas rapidas de PID (100 Hz+), pois o buffer Serial pode introduzir atrasos.

## 3. Barramento I2C (`Wire.h`)

O I2C permite conectar dezenas de sensores (IMU MPU6050, OLED SSD1306, sensor de distancia VL53L0X) usando apenas dois fios compartilhados:
- **SDA (Dados)** e **SCL (Clock)**, com resistores de pull-up (tipicamente `4,7 kOhm` para `VCC`, ja presentes na maioria dos modulos comerciais).
- Cada dispositivo responde por um **endereco de 7 bits** (ex.: `0x68` para o MPU6050).
- Pinos padrao no Arduino Uno: `A4 (SDA)` e `A5 (SCL)`. No ESP32: `GPIO21 (SDA)` e `GPIO22 (SCL)`.
