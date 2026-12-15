# Simulacao 02: Alerta de Distancia com HC-SR04 e Barra de LEDs

Simulacao de leitura de sensor ultrassonico HC-SR04 com calculo de distancia em centimetros e sinalizacao visual de proximidade por tres faixas (seguro, atencao, critico).

## Componentes

- 1x Arduino Uno R3
- 1x Sensor ultrassonico HC-SR04
- 3x LEDs (verde, amarelo, vermelho)
- 3x Resistores de 220 Ohm

## Esquema de Ligacao

| Componente | Pino Arduino | Observacao |
| --- | --- | --- |
| HC-SR04 VCC | 5V | Alimentacao regulada de 5 V |
| HC-SR04 GND | GND | Referencia comum |
| HC-SR04 TRIG | D11 | Disparo de pulso de 10 us |
| HC-SR04 ECHO | D12 | Retorno proporcional ao tempo de voo |
| LED Verde (Seguro) | D5 | Aceso quando distancia > 40 cm |
| LED Amarelo (Atencao) | D4 | Aceso entre 15 cm e 40 cm |
| LED Vermelho (Critico) | D3 | Aceso quando distancia < 15 cm |

## Principio de Calculo

A velocidade do som no ar a 20 C e aproximadamente `343 m/s` (`0,0343 cm/us`). Como o pulso percorre o trajeto de ida e volta ate o obstaculo:

```text
distancia_cm = (duracao_us * 0.0343) / 2.0
```
