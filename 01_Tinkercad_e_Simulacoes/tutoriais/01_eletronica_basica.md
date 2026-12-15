# Fundamentos de Eletronica Basica para Robotica

Guia de referencia rapida para dimensionamento seguro de circuitos em 5 V (Arduino Uno) e 3,3 V (ESP32).

## 1. Lei de Ohm e Potencia Eletrica

As tres grandezas fundamentais relacionam-se por:

```text
V = R * I
P = V * I = I^2 * R
```

- `V`: tensao eletrica em Volts (V)
- `I`: corrente eletrica em Amperes (A)
- `R`: resistencia eletrica em Ohms (Ohm)
- `P`: potencia dissipada em Watts (W)

### Exemplo: Resistor Limitador para LED

Considere um pino digital de 5 V acionando um LED vermelho com queda de tensao direta `V_led = 2,0 V` e corrente segura `I = 15 mA (0,015 A)`:

```text
R = (V_fonte - V_led) / I
R = (5,0 - 2,0) / 0,015 = 200 Ohm
```

Utiliza-se o valor comercial imediatamente superior, como **220 Ohm** ou **330 Ohm** (resistor de 1/4 W suporta ate 250 mW; a dissipacao aqui e `3,0 * 0,015 = 45 mW`).

## 2. Limites de Corrente de Pinos de Microcontroladores

Nunca ligue motores DC, reles ou varios LEDs de alta potencia diretamente a pinos digitais.

| Placa | Tensao Logica | Corrente Recomendada por Pino | Corrente Maxima Absoluta por Pino |
| --- | --- | --- | --- |
| Arduino Uno (ATmega328P) | 5,0 V | 20 mA | 40 mA |
| ESP32 (ESP-WROOM-32) | 3,3 V | 12 mA | 40 mA (total por grupo limitado) |

## 3. Divisor de Tensao

Usado para adaptar sinais de sensores 5 V para entradas 3,3 V (ex.: pino ECHO do HC-SR04 ligado ao ESP32) ou para leitura de baterias via ADC.

```text
V_in (5 V) ---[ R1 ]---+--- V_out
                       |
                     [ R2 ]
                       |
                      GND

V_out = V_in * (R2 / (R1 + R2))
```

Para converter 5 V em aproximadamente 3,3 V:
- `R1 = 1 kOhm`
- `R2 = 2 kOhm`
- `V_out = 5,0 * (2000 / 3000) = 3,33 V`

## 4. Entradas Digitais: Pull-up e Pull-down

Um pino configurado como entrada (`INPUT`) sem referencia definida fica em estado flutuante (alta impedancia), sofrendo interferencia eletromagnetica e gerando leituras aleatorias.

- **Pull-down externo**: resistor de 10 kOhm entre o pino e `GND`; o botao liga o pino a `VCC` (pressionado = `HIGH`).
- **Pull-up interno (`INPUT_PULLUP`)**: ativa o resistor interno do microcontrolador (20 kOhm a 50 kOhm no ATmega328P); o botao liga o pino a `GND` (solto = `HIGH`, pressionado = `LOW`).

```text
Modo recomendado (INPUT_PULLUP):
Pino Digital ---+--- [ Botao ] --- GND
                |
        (resistor interno para VCC)
```

## 5. Boas Praticas Antes de Energizar

1. Compartilhe o referencial de terra (`GND`) entre a placa logica e fontes externas de potencia.
2. Verifique polaridade de LEDs (catodo no lado chanfrado/perna menor), capacitores eletroliticos e baterias.
3. Confira se o circuito nao possui curto direto entre `5V`/`3V3` e `GND`.
4. Alimente motores por fonte separada da porta USB do computador para evitar resets por queda de tensao.
