# 01 - Tinkercad e Simulacoes

Material introdutorio de eletronica aplicada a robotica, esquemas de ligacao e projetos simulaveis antes da montagem em protoboard fisica. Para aulas em video relacionadas a este modulo, consulte [VIDEOS_E_CURSOS.md](../VIDEOS_E_CURSOS.md).

## Conteudo

### Tutoriais
- [01_eletronica_basica.md](tutoriais/01_eletronica_basica.md): Lei de Ohm, calculo de resistores para LEDs, divisores de tensao e entradas digitais (pull-up / pull-down).
- [02_pwm_e_ponte_h.md](tutoriais/02_pwm_e_ponte_h.md): modulacao por largura de pulso (PWM), acionamento de cargas indutivas, diodo flyback e controle de sentido com Ponte H.
- [03_sensores_analogicos_e_serial.md](tutoriais/03_sensores_analogicos_e_serial.md): conversor ADC (10/12 bits), leitura de LDR/NTC, comunicacao UART Serial e barramento I2C.

### Simulacoes Prontas
| Simulacao | Conceitos Abordados | Arquivos |
| --- | --- | --- |
| Semaforo com Botao de Pedestres | Saidas digitais, `INPUT_PULLUP`, debounce de botao e maquina de estados | [README](simulacoes/01_semaforo_pedestres/README.md), [Sketch](simulacoes/01_semaforo_pedestres/01_semaforo_pedestres.ino), [Wokwi JSON](simulacoes/01_semaforo_pedestres/diagram.json) |
| Alerta de Distancia com HC-SR04 | Leitura de pulso ultrassonico, conversao de tempo de voo e barra de LEDs | [README](simulacoes/02_sensor_distancia_led/README.md), [Sketch](simulacoes/02_sensor_distancia_led/02_sensor_distancia_led.ino), [Wokwi JSON](simulacoes/02_sensor_distancia_led/diagram.json) |
| Iluminacao Automatica com LDR e PWM | Leitura analogica, filtro exponencial (EMA) e controle de brilho PWM | [README](simulacoes/03_sensor_luz_ldr_pwm/README.md), [Sketch](simulacoes/03_sensor_luz_ldr_pwm/03_sensor_luz_ldr_pwm.ino), [Wokwi JSON](simulacoes/03_sensor_luz_ldr_pwm/diagram.json) |
| Motor DC (Ponte H) via Monitor Serial | Protocolo Serial (`F/R/P/V`), controle de sentido e velocidade PWM | [README](simulacoes/04_controle_motor_l298n_serial/README.md), [Sketch](simulacoes/04_controle_motor_l298n_serial/04_controle_motor_l298n_serial.ino), [Wokwi JSON](simulacoes/04_controle_motor_l298n_serial/diagram.json) |

## Como Executar no Tinkercad Circuits

1. Acesse o editor de circuitos do Tinkercad e crie um novo projeto.
2. Adicione um **Arduino Uno R3** e os componentes listados no `README.md` da simulacao escolhida.
3. Reproduza as conexoes conforme a tabela de pinagem descrita no documento da simulacao.
4. Abra a aba **Codigo**, selecione o modo **Texto** e cole o conteudo do arquivo `.ino`.
5. Inicie a simulacao e acompanhe a saida pelo **Monitor Serial** (9600 bps).

## Como Executar no Wokwi

1. Crie um projeto de Arduino Uno no Wokwi.
2. Substitua o conteudo da aba `diagram.json` pelo arquivo `diagram.json` da simulacao.
3. Copie o codigo `.ino` correspondente para a aba principal do sketch e execute a simulacao.
