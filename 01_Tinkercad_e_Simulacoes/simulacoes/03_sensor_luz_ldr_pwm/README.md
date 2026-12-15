# Simulacao 03: Controle Automatico de Iluminacao com LDR e PWM

Leitura de luminosidade ambiente com fotoresistor (LDR) em divisor de tensao, suavizada por filtro exponencial (EMA), controlando o brilho de um LED por PWM de forma inversamente proporcional a luz externa.

## Componentes

- 1x Arduino Uno R3
- 1x Fotoresistor (LDR)
- 1x Resistor de 10 kOhm (divisor de tensao do LDR)
- 1x LED branco ou azul
- 1x Resistor de 220 Ohm (limitador de corrente do LED)

## Esquema de Ligacao

| Componente | Pino Arduino | Observacao |
| --- | --- | --- |
| LDR terminal 1 | 5V | Alimentacao do divisor |
| LDR terminal 2 + Resistor 10 kOhm | A0 | Ponto medio do divisor resistivo |
| Outro lado do Resistor 10 kOhm | GND | Referencia de terra |
| Anodo do LED (via resistor 220 Ohm) | D9 (PWM) | Saida PWM proporcional a escuridao |
| Catodo do LED | GND | Referencia de terra |

## Filtro Exponencial (EMA)

O codigo [03_sensor_luz_ldr_pwm.ino](03_sensor_luz_ldr_pwm.ino) aplica media movel exponencial (`alpha = 0.2`) para evitar cintilacao rapida do LED sob iluminacao fluorescente ou ruido de leitura.
