# Projeto 03: Controle de Servomotor por Potenciometro

Leitura analogica de um potenciometro linear de 10 kOhm com filtro de media movel para comandar suavemente um servomotor SG90 entre 0 e 180 graus.

## Lista de Componentes (BOM)

| Qtd | Componente | Especificacao Sugerida |
| --- | --- | --- |
| 1 | Arduino Uno R3 | Microcontrolador principal |
| 1 | Micro servomotor SG90 | 4,8 V a 6 V, torque ~1,8 kg.cm |
| 1 | Potenciometro linear 10 kOhm | Divisor de tensao analogico |
| 1 | Capacitor eletrolitico 100 uF (opcional) | Desacoplamento nos terminais de alimentacao do servo |

## Mapa de Pinagem

| Componente | Pino Arduino | Observacao |
| --- | --- | --- |
| Potenciometro pino central (wiper) | A0 | Pinos externos em 5V e GND |
| Servo SG90 sinal (laranja/amarelo) | D9 | Sinal PWM de 50 Hz (periodo de 20 ms) |
| Servo SG90 VCC (vermelho) | 5V externo | Usar fonte externa de 5 V se houver carga mecanica |
| Servo SG90 GND (marrom) | GND | Referencia comum com o Arduino |

## Protocolo de Acionamento do Servo

O arquivo [03_controle_servo_potenciometro.ino](03_controle_servo_potenciometro.ino) gera o pulso de controle de 50 Hz explicitamente sem depender de bibliotecas externas:
- **Periodo total**: `20000 us` (50 Hz)
- **0 graus**: pulso em `HIGH` de `544 us`
- **90 graus**: pulso em `HIGH` de ~`1472 us`
- **180 graus**: pulso em `HIGH` de `2400 us`
