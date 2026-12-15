/*
 * Projeto 03 - Controle de Servomotor SG90 por Potenciometro
 * Gera pulso PWM padrao de 50 Hz (544 us a 2400 us) sem dependencias externas
 * e aplica filtro de media movel no ADC para eliminar trepidacao (jitter).
 */

const uint8_t PIN_POTENCIOMETRO = A0;
const uint8_t PIN_SERVO = 9;

const int PULSO_MIN_US = 544;
const int PULSO_MAX_US = 2400;
const unsigned long PERIODO_SERVO_US = 20000UL;
const uint8_t JANELA_MEDIA = 8;

int bufferLeituras[JANELA_MEDIA] = {0};
uint8_t indiceBuffer = 0;
long somaBuffer = 0;
unsigned long ultimoLogMs = 0;

int lerPotenciometroFiltrado() {
  somaBuffer -= bufferLeituras[indiceBuffer];
  int leituraAtual = analogRead(PIN_POTENCIOMETRO);
  bufferLeituras[indiceBuffer] = leituraAtual;
  somaBuffer += leituraAtual;

  indiceBuffer = (indiceBuffer + 1) % JANELA_MEDIA;
  return static_cast<int>(somaBuffer / JANELA_MEDIA);
}

void emitirPulsoServo(int anguloGraus) {
  int anguloLimitado = constrain(anguloGraus, 0, 180);
  int larguraPulsoUs = map(anguloLimitado, 0, 180, PULSO_MIN_US, PULSO_MAX_US);

  digitalWrite(PIN_SERVO, HIGH);
  delayMicroseconds(larguraPulsoUs);
  digitalWrite(PIN_SERVO, LOW);

  unsigned long tempoRestanteUs = PERIODO_SERVO_US - static_cast<unsigned long>(larguraPulsoUs);
  delayMicroseconds(tempoRestanteUs);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_SERVO, OUTPUT);
  digitalWrite(PIN_SERVO, LOW);

  // Pre-carrega o filtro para evitar transiente inicial brusco
  int valorInicial = analogRead(PIN_POTENCIOMETRO);
  for (uint8_t i = 0; i < JANELA_MEDIA; ++i) {
    bufferLeituras[i] = valorInicial;
    somaBuffer += valorInicial;
  }

  Serial.println(F("Controle de servomotor iniciado."));
}

void loop() {
  int adcFiltrado = lerPotenciometroFiltrado();
  int angulo = map(adcFiltrado, 0, 1023, 0, 180);

  emitirPulsoServo(angulo);

  unsigned long agora = millis();
  if (agora - ultimoLogMs >= 300) {
    ultimoLogMs = agora;
    Serial.print(F("ADC: "));
    Serial.print(adcFiltrado);
    Serial.print(F(" | Angulo: "));
    Serial.print(angulo);
    Serial.println(F(" graus"));
  }
}
