# Resumo Tecnico: Placas Arduino Uno e ESP32

Ficha comparativa de referencia rapida para selecao de microcontrolador, mapeamento de pinos e prevencao de erros eletricos em bancada.

## Comparativo Geral

| Caracteristica | Arduino Uno R3 (ATmega328P) | ESP32 DevKit (ESP-WROOM-32) |
| --- | --- | --- |
| Arquitetura | 8-bit AVR (1 core) | 32-bit Xtensa LX6 (Dual-Core) |
| Clock | 16 MHz | Ate 240 MHz |
| Memoria Flash | 32 KB (0,5 KB bootloader) | 4 MB (tipico) |
| SRAM | 2 KB | 520 KB |
| Tensao Logica (GPIO) | 5,0 V | 3,3 V (NAO tolerante a 5 V) |
| Alimentacao recomendada (VIN) | 7 V a 12 V | 5 V via USB ou VIN (regulador 3,3 V interno) |
| Resolucao ADC | 10 bits (`0..1023`, 6 canais `A0..A5`) | 12 bits (`0..4095`, ADC1 e ADC2) |
| Pinos PWM | 6 (`D3, D5, D6, D9, D10, D11`) | Praticamente todos os GPIOs de saida (LEDC, 16 canais) |
| Conectividade nativa | Nenhuma (apenas UART/I2C/SPI) | Wi-Fi 802.11 b/g/n e Bluetooth Classic/BLE |
| Uso ideal | Eletronica basica, sensores 5 V, ensino | IoT, telemetria, TinyML, controle rapido |

## Barramentos Padrao

| Barramento | Arduino Uno R3 | ESP32 (Padrao Arduino Core) |
| --- | --- | --- |
| UART (Serial) | `D0 (RX)`, `D1 (TX)` | `GPIO3 (RX0)`, `GPIO1 (TX0)` / `UART2: GPIO16, GPIO17` |
| I2C | `A4 (SDA)`, `A5 (SCL)` | `GPIO21 (SDA)`, `GPIO22 (SCL)` |
| SPI | `D11 (MOSI)`, `D12 (MISO)`, `D13 (SCK)`, `D10 (SS)` | `GPIO23 (MOSI)`, `GPIO19 (MISO)`, `GPIO18 (SCK)`, `GPIO5 (CS)` |

## Cuidados Criticos de Pinagem no ESP32

- **Pinos somente entrada (sem pull-up/pull-down interno)**: `GPIO34`, `GPIO35`, `GPIO36 (VP)`, `GPIO39 (VN)`.
- **Pinos conectados a memoria Flash interna (nao utilizar)**: `GPIO6` a `GPIO11`.
- **Strapping pins (afetam modo de boot)**: `GPIO0`, `GPIO2`, `GPIO12`, `GPIO15`. Evite conectar cargas que forcem `GPIO12` para `HIGH` durante o boot.
- **ADC2 e Wi-Fi**: quando o Wi-Fi esta ativo, os canais do **ADC2** nao podem ser lidos; utilize os canais do **ADC1** (`GPIO32..GPIO39`) para sensores analogicos.
