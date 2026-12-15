# Simulacao 01: Semaforo com Botao de Pedestres

Circuito introdutorio com maquina de estados nao bloqueante (`millis()`), leitura de botao com `INPUT_PULLUP` e debounce por software.

## Componentes

- 1x Arduino Uno R3
- 3x LEDs para veiculos (vermelho, amarelo, verde)
- 2x LEDs para pedestres (vermelho, verde)
- 5x Resistores de 220 Ohm
- 1x Botao tactil (pushbutton)

## Esquema de Ligacao

| Componente | Pino Arduino | Observacao |
| --- | --- | --- |
| LED Veiculos Vermelho | D10 | Em serie com resistor 220 Ohm para GND |
| LED Veiculos Amarelo | D9 | Em serie com resistor 220 Ohm para GND |
| LED Veiculos Verde | D8 | Em serie com resistor 220 Ohm para GND |
| LED Pedestre Vermelho | D7 | Em serie com resistor 220 Ohm para GND |
| LED Pedestre Verde | D6 | Em serie com resistor 220 Ohm para GND |
| Botao Pedestre | D2 | Outro terminal ligado diretamente ao GND |

## Comportamento Esperado

1. Em repouso, o sinal permanece verde para veiculos e vermelho para pedestres.
2. Ao pressionar o botao, uma solicitacao e registrada com filtro de debounce (50 ms) e tempo minimo de verde respeitado.
3. O ciclo transita por **Amarelo (2 s)** -> **Travessia de Pedestres (5 s)** -> **Aviso de Encerramento piscando verde (2 s)** -> retorno ao estado inicial.
