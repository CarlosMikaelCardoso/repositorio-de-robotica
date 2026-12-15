# Projeto 02: Robo de Desvio de Obstaculos com Sensor Ultrassonico

Robo autonomo diferencial que monitora a distancia frontal com sensor HC-SR04 filtrado por mediana de tres leituras, executando recuo e giro controlado ao detectar obstaculos proximos.

## Lista de Componentes (BOM)

| Qtd | Componente | Especificacao Sugerida |
| --- | --- | --- |
| 1 | Arduino Uno R3 | Microcontrolador principal |
| 1 | Sensor ultrassonico HC-SR04 | Alcance de 2 cm a 400 cm |
| 1 | Driver Ponte H L298N | Acionamento de 2 motores DC |
| 2 | Motores DC com reducao + rodas | 3 V a 6 V |
| 1 | Chassi 2WD e bateria 7,4 V | Estrutura e alimentacao |

## Mapa de Pinagem

| Sinal | Pino Arduino | Destino |
| --- | --- | --- |
| `PIN_TRIG` | D11 | `TRIG` do HC-SR04 |
| `PIN_ECHO` | D12 | `ECHO` do HC-SR04 |
| `PIN_ENA` / `IN1` / `IN2` | D5 / D6 / D7 | Canal esquerdo do L298N |
| `PIN_IN3` / `IN4` / `PIN_ENB` | D8 / D9 / D10 | Canal direito do L298N |

## Estrategia de Filtragem e Manobra

Leituras ultrassonicas isoladas sofrem com reflexoes obliquas e ruidos eletricos dos motores. O codigo em [02_robo_desvio_ultrassonico.ino](02_robo_desvio_ultrassonico.ino) aplica:
1. **Filtro de mediana (3 amostras)** para rejeitar picos espurios antes de decidir pela manobra.
2. **Alternancia de direcao de giro** a cada obstaculo encontrado, reduzindo a chance de o robo ficar preso em cantos.
