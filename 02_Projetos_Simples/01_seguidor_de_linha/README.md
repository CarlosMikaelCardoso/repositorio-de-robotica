# Projeto 01: Robo Seguidor de Linha (2 Sensores IR)

Robo diferencial capaz de acompanhar uma faixa escura sobre superficie clara utilizando dois modulos sensores infravermelhos TCRT5000 e uma ponte H L298N.

## Lista de Componentes (BOM)

| Qtd | Componente | Especificacao Sugerida |
| --- | --- | --- |
| 1 | Arduino Uno R3 | Microcontrolador principal |
| 1 | Driver Ponte H L298N | Controle de 2 motores DC |
| 2 | Motores DC com caixa de reducao + rodas | 3 V a 6 V (tipo motor amarelo TT) |
| 1 | Chassi 2WD com roda boba | Acrilico ou MDF |
| 2 | Modulos sensores IR TCRT5000 | Saida digital ajustavel por trimpot |
| 1 | Bateria 2S (7,4 V) ou 6x AA (9 V) | Alimentacao dos motores |
| 1 | Chave liga/desliga e jumpers | Conexoes |

## Mapa de Pinagem

| Sinal | Pino Arduino | Destino |
| --- | --- | --- |
| `PIN_IR_ESQ` | D2 | Saida `D0` do TCRT5000 esquerdo |
| `PIN_IR_DIR` | D3 | Saida `D0` do TCRT5000 direito |
| `PIN_ENA` | D5 (PWM) | `ENA` do L298N (motor esquerdo) |
| `PIN_IN1` | D6 | `IN1` do L298N |
| `PIN_IN2` | D7 | `IN2` do L298N |
| `PIN_IN3` | D8 | `IN3` do L298N |
| `PIN_IN4` | D9 | `IN4` do L298N |
| `PIN_ENB` | D10 (PWM) | `ENB` do L298N (motor direito) |

## Calibracao dos Sensores

1. Posicione os dois sensores a cerca de 8 mm a 12 mm do piso, espacados de forma que a faixa preta fique entre eles em linha reta.
2. Gire o trimpot de cada modulo TCRT5000 ate o LED de sinalizacao acender sobre o fundo branco e apagar sobre a linha preta (ou ajuste a constante `LINHA_NIVEL_LOGICO` no arquivo [01_seguidor_de_linha.ino](01_seguidor_de_linha.ino)).
3. Para maior suavidade e velocidade em curvas fechadas, evolua este projeto para o controlador continuo em [../../03_Autonomia_e_Navegacao/controle_pid/README.md](../../03_Autonomia_e_Navegacao/controle_pid/README.md).
