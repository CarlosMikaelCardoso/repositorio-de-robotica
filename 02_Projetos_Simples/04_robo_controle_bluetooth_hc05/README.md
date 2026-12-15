# Projeto 04: Robo Controlado por Bluetooth (HC-05 / Serial)

Controle remoto de um robo diferencial 2WD via modulo Bluetooth HC-05 (ou Monitor Serial) com ajuste dinamico de velocidade e mecanismo de seguranca (*failsafe* / *dead-man switch*) que interrompe os motores caso a conexao caia.

## Lista de Componentes (BOM)

| Qtd | Componente | Especificacao Sugerida |
| --- | --- | --- |
| 1 | Arduino Uno R3 | Microcontrolador principal |
| 1 | Modulo Bluetooth HC-05 ou HC-06 | UART 9600 bps, nivel logico RX de 3,3 V |
| 1 | Driver Ponte H L298N | Controle de 2 motores DC |
| 2 | Resistores (1 kOhm e 2 kOhm) | Divisor de tensao para o pino RX do HC-05 |
| 2 | Motores DC com reducao + chassi 2WD | Alimentacao externa 7,4 V |

## Mapa de Pinagem

| Sinal | Pino Arduino | Destino |
| --- | --- | --- |
| `PIN_BT_RX` | D2 (`SoftwareSerial` RX) | Pino `TXD` do HC-05 |
| `PIN_BT_TX` | D3 (`SoftwareSerial` TX) | Divisor 5 V -> 3,3 V -> pino `RXD` do HC-05 |
| `PIN_ENA` / `IN1` / `IN2` | D5 / D6 / D7 | Canal esquerdo do L298N |
| `PIN_IN3` / `IN4` / `PIN_ENB` | D8 / D9 / D10 | Canal direito do L298N |

## Protocolo de Comandos (9600 bps)

| Caractere | Acao |
| --- | --- |
| `F` | Avancar em linha reta |
| `B` | Recuar |
| `L` | Girar para a esquerda |
| `R` | Girar para a direita |
| `S` | Parar imediatamente |
| `1`..`9` | Ajustar nivel de velocidade PWM (de 30% a 100%) |

## Seguranca (Failsafe)

Se o robo estiver em movimento e nenhum novo comando chegar dentro de `TIMEOUT_FAILSAFE_MS` (`800 ms`), o firmware em [04_robo_controle_bluetooth_hc05.ino](04_robo_controle_bluetooth_hc05.ino) zera automaticamente os motores para evitar colisoes por perda de enlace Bluetooth.
