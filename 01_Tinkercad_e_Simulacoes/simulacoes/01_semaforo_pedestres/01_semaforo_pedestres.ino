/*
 * Simulacao 01 - Semaforo com Botao de Pedestres (Arduino Uno)
 * Utiliza maquina de estados baseada em millis() para evitar bloqueio com delay().
 */

const uint8_t PIN_CARRO_VERMELHO = 10;
const uint8_t PIN_CARRO_AMARELO = 9;
const uint8_t PIN_CARRO_VERDE = 8;
const uint8_t PIN_PEDESTRE_VERMELHO = 7;
const uint8_t PIN_PEDESTRE_VERDE = 6;
const uint8_t PIN_BOTAO_PEDESTRE = 2;

const unsigned long TEMPO_MINIMO_VERDE_MS = 4000;
const unsigned long TEMPO_AMARELO_MS = 2000;
const unsigned long TEMPO_TRAVESSIA_MS = 5000;
const unsigned long TEMPO_AVISO_PEDESTRE_MS = 2000;
const unsigned long INTERVALO_PISCA_MS = 250;
const unsigned long DEBOUNCE_MS = 50;

enum EstadoSemaforo {
  ESTADO_CARRO_VERDE,
  ESTADO_CARRO_AMARELO,
  ESTADO_PEDESTRE_VERDE,
  ESTADO_PEDESTRE_AVISO
};

EstadoSemaforo estadoAtual = ESTADO_CARRO_VERDE;
unsigned long instanteInicioEstado = 0;
unsigned long ultimoDebounceMs = 0;
bool pedidoTravessia = false;
bool leituraAnteriorBotao = HIGH;

void aplicarSaidas(bool carroVermelho, bool carroAmarelo, bool carroVerde,
                   bool pedestreVermelho, bool pedestreVerde) {
  digitalWrite(PIN_CARRO_VERMELHO, carroVermelho);
  digitalWrite(PIN_CARRO_AMARELO, carroAmarelo);
  digitalWrite(PIN_CARRO_VERDE, carroVerde);
  digitalWrite(PIN_PEDESTRE_VERMELHO, pedestreVermelho);
  digitalWrite(PIN_PEDESTRE_VERDE, pedestreVerde);
}

void mudarEstado(EstadoSemaforo novoEstado, unsigned long agora) {
  estadoAtual = novoEstado;
  instanteInicioEstado = agora;
}

void verificarBotao(unsigned long agora) {
  bool leituraAtual = digitalRead(PIN_BOTAO_PEDESTRE);

  if (leituraAtual != leituraAnteriorBotao) {
    ultimoDebounceMs = agora;
    leituraAnteriorBotao = leituraAtual;
    return;
  }

  if (leituraAtual == HIGH || (agora - ultimoDebounceMs) < DEBOUNCE_MS) {
    return;
  }

  if (!pedidoTravessia && estadoAtual == ESTADO_CARRO_VERDE) {
    pedidoTravessia = true;
    Serial.println(F("Solicitacao de travessia registrada."));
  }
}

void atualizarSemaforo(unsigned long agora) {
  unsigned long tempoNoEstado = agora - instanteInicioEstado;

  switch (estadoAtual) {
    case ESTADO_CARRO_VERDE:
      aplicarSaidas(false, false, true, true, false);
      if (pedidoTravessia && tempoNoEstado >= TEMPO_MINIMO_VERDE_MS) {
        pedidoTravessia = false;
        Serial.println(F("Estado: AMARELO (veiculos)"));
        mudarEstado(ESTADO_CARRO_AMARELO, agora);
      }
      break;

    case ESTADO_CARRO_AMARELO:
      aplicarSaidas(false, true, false, true, false);
      if (tempoNoEstado >= TEMPO_AMARELO_MS) {
        Serial.println(F("Estado: VERDE (pedestres)"));
        mudarEstado(ESTADO_PEDESTRE_VERDE, agora);
      }
      break;

    case ESTADO_PEDESTRE_VERDE:
      aplicarSaidas(true, false, false, false, true);
      if (tempoNoEstado >= TEMPO_TRAVESSIA_MS) {
        Serial.println(F("Estado: AVISO DE ENCERRAMENTO (pedestres)"));
        mudarEstado(ESTADO_PEDESTRE_AVISO, agora);
      }
      break;

    case ESTADO_PEDESTRE_AVISO: {
      bool fasePisca = ((tempoNoEstado / INTERVALO_PISCA_MS) % 2) == 0;
      aplicarSaidas(true, false, false, false, fasePisca);
      if (tempoNoEstado >= TEMPO_AVISO_PEDESTRE_MS) {
        Serial.println(F("Estado: VERDE (veiculos)"));
        mudarEstado(ESTADO_CARRO_VERDE, agora);
      }
      break;
    }
  }
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_CARRO_VERMELHO, OUTPUT);
  pinMode(PIN_CARRO_AMARELO, OUTPUT);
  pinMode(PIN_CARRO_VERDE, OUTPUT);
  pinMode(PIN_PEDESTRE_VERMELHO, OUTPUT);
  pinMode(PIN_PEDESTRE_VERDE, OUTPUT);
  pinMode(PIN_BOTAO_PEDESTRE, INPUT_PULLUP);

  instanteInicioEstado = millis();
  Serial.println(F("Semaforo iniciado. Estado: VERDE (veiculos)"));
}

void loop() {
  unsigned long agora = millis();
  verificarBotao(agora);
  atualizarSemaforo(agora);
}
