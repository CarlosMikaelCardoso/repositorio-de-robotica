# 02 - Projetos Simples

Projetos praticos iniciais em Arduino Uno com foco em integracao entre sensores, drivers de potencia e atuadores. Cada pasta contem lista de componentes (BOM), mapa de conexoes e codigo-fonte pronto para compilacao.

## Catalogo de Projetos

| Projeto | Sensores e Atuadores | Conceito Principal | Pasta |
| --- | --- | --- | --- |
| Seguidor de Linha Basico | 2x TCRT5000 + L298N + 2x Motores DC | Controle reativo diferencial (bang-bang) | [01_seguidor_de_linha/](01_seguidor_de_linha/README.md) |
| Robo de Desvio Ultrassonico | HC-SR04 + L298N + 2x Motores DC | Leitura com mediana e maquina de manobra | [02_robo_desvio_ultrassonico/](02_robo_desvio_ultrassonico/README.md) |
| Controle de Servo por Potenciometro | Potenciometro 10 kOhm + Servo SG90 | Leitura ADC com media movel e pulso PWM 50 Hz | [03_controle_servo_potenciometro/](03_controle_servo_potenciometro/README.md) |

## Recomendacoes de Montagem

- Utilize bateria dedicada (ex.: 2S Li-Ion 7,4 V ou suporte para 6x pilhas AA) para alimentar os motores no driver L298N.
- Interligue o terminal `GND` da bateria/driver ao pino `GND` do Arduino.
- Teste a direcao de rotacao de cada motor antes de colocar o chassi no chao; se algum motor girar invertido, troque os dois fios do motor na borneira do L298N ou inverta os pinos `IN` no codigo.
