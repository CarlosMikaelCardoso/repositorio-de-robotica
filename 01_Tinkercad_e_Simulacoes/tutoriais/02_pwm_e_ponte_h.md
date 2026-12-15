# PWM, Cargas Indutivas e Ponte H

Fundamentos para controle de velocidade e sentido de rotacao em motores DC e atuadores.

## 1. Modulacao por Largura de Pulso (PWM)

O PWM simula uma tensao analogica variando a fracao de tempo em que um sinal digital permanece em nivel alto (`HIGH`) dentro de um periodo fixo. Essa fracao chama-se **ciclo de trabalho (duty cycle)**.

```text
Duty Cycle 25%:  |--|______|--|______  (tensao media ~ 1,25 V em sistema 5 V)
Duty Cycle 50%:  |----|____|----|____  (tensao media ~ 2,50 V em sistema 5 V)
Duty Cycle 75%:  |------|__|------|__  (tensao media ~ 3,75 V em sistema 5 V)
```

No Arduino Uno, a funcao `analogWrite(pino, valor)` aceita valores de `0` (0%) a `255` (100%) nos pinos marcados com `~` (`3, 5, 6, 9, 10, 11`).

## 2. Por Que Motores Exigem Drivers

Motores DC sao cargas indutivas com duas caracteristicas criticas:
1. **Corrente de partida (stall current)**: pode ultrapassar 500 mA a 2 A, excedendo em muito o limite de 20 mA de um pino digital.
2. **Forca contra-eletromotriz (pico indutivo)**: ao desligar o motor abruptamente, o campo magnetico colapsa e gera um pico de tensao reversa capaz de danificar transistores e o microcontrolador.

Para acionamento unidirecional simples, utiliza-se um transistor MOSFET de nivel logico (ou NPN como TIP120/2N2222 para baixa corrente) em conjunto com um **diodo flyback** (ex.: 1N4007 ou 1N5819) em antiparalelo com os terminais do motor.

## 3. Funcionamento da Ponte H

Uma Ponte H utiliza quatro chaves (transistores/MOSFETs) dispostas em formato de "H" ao redor do motor para permitir inversao de polaridade sem trocar fios.

```text
          +V_motor
          /      \
       [S1]      [S2]
        |          |
        +--( M )---+
        |          |
       [S3]      [S4]
          \      /
            GND
```

| Estado das Chaves | Comportamento do Motor |
| --- | --- |
| S1 e S4 fechadas (S2, S3 abertas) | Gira no sentido horario |
| S2 e S3 fechadas (S1, S4 abertas) | Gira no sentido anti-horario |
| S3 e S4 fechadas (S1, S2 abertas) | Freio dinamico (terminais em curto via GND) |
| Todas abertas | Roda livre (desaceleracao por inercia) |
| S1 e S3 fechadas simultaneamente | **PROIBIDO** (curto-circuito direto na fonte) |

## 4. Tabela Verdade do Driver L298N (Canal A)

Drivers integrados como o L298N e o TB6612FNG evitam o curto-circuito interno e expoem pinos logicos de direcao e velocidade:

| ENA (PWM) | IN1 | IN2 | Acao no Motor |
| --- | --- | --- | --- |
| `0` | X | X | Desligado (roda livre) |
| `1..255` | `HIGH` | `LOW` | Avanco com velocidade proporcional ao PWM |
| `1..255` | `LOW` | `HIGH` | Reverso com velocidade proporcional ao PWM |
| `255` | `LOW` | `LOW` | Freio |

Nota de dimensionamento: o L298N usa transistores bipolares (BJT) e apresenta queda interna de ~1,8 V a 2,5 V. Para motores de 6 V, recomenda-se alimentar a entrada de potencia (`+12V`/`VMS`) com 7,4 V (bateria 2S LiPo/Li-Ion) ou optar pelo driver MOSFET **TB6612FNG** para maior eficiencia energetica.
