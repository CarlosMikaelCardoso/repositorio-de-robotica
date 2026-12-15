# Simulacao 04: Controle de Motor DC (Ponte H) via Monitor Serial

Simulacao de comando interativo de sentido e velocidade (PWM) para um canal de Ponte H (L298N ou L293D no Tinkercad), utilizando protocolo textual simples via porta Serial.

## Componentes

- 1x Arduino Uno R3
- 1x Ponte H L293D (Tinkercad) ou L298N (bancada fisica)
- 1x Motor DC (ou 2 LEDs indicadores de sentido em simulacao no Wokwi)
- 2x Resistores de 220 Ohm (quando usar LEDs indicadores de sentido)

## Esquema de Ligacao

| Sinal | Pino Arduino | Destino na Ponte H |
| --- | --- | --- |
| `PIN_ENA` | D5 (PWM) | `Enable 1,2` / `ENA` |
| `PIN_IN1` | D6 | `Input 1` / `IN1` |
| `PIN_IN2` | D7 | `Input 2` / `IN2` |

## Comandos Aceitos no Monitor Serial (9600 bps)

| Comando | Acao |
| --- | --- |
| `F` | Girar para frente na velocidade atual |
| `R` | Girar em reverso na velocidade atual |
| `P` | Parar o motor (freio/desligado) |
| `V<0..255>` | Ajustar PWM (ex.: `V180` ajusta para 180) |
