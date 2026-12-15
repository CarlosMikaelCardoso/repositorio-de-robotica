/*
 * Simulacao 02 - Alerta de Distancia com HC-SR04 e LEDs (Arduino Uno)
 */

const uint8_t PIN_TRIG = 11;
const uint8_t PIN_ECHO = 12;
const uint8_t PIN_LED_VERDE = 5;
const uint8_t PIN_LED_AMARELO = 4;
const uint8_t PIN_LED_VERMELHO = 3;

const unsigned long TIMEOUT_ECHO_US = 30000UL;  // ~5 m maximo
const float FATOR_CM_POR_US = 0.0343f / 2.0f;
const float LIMITE_CRITICO_CM = 15.0f;
const float LIMITE_ATENCAO_CM = 40.0f;

float medirDistanciaCm() {
  digitalWrite(PIN_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PIN_TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PIN_TRIG, LOW);

  unsigned long duracaoUs = pulseIn(PIN_ECHO, HIGH, TIMEOUT_ECHO_US);
  if (duracaoUs == 0) {
    return -1.0f;  // Sem eco valido dentro do alcance
  }

  return static_cast<float>(duracaoUs) * FATOR_CM_POR_US;
}

void atualizarIndicadores(float distanciaCm) {
  bool foraDeAlcance = (distanciaCm < 0.0f);
  bool critico = !foraDeAlcance && (distanciaCm < LIMITE_CRITICO_CM);
  bool atencao = !foraDeAlcance && (distanciaCm >= LIMITE_CRITICO_CM && distanciaCm <= LIMITE_ATENCAO_CM);
  bool seguro = foraDeAlcance || (distanciaCm > LIMITE_ATENCAO_CM);

  digitalWrite(PIN_LED_VERMELHO, critico);
  digitalWrite(PIN_LED_AMARELO, atencao);
  digitalWrite(PIN_LED_VERDE, seguro);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_TRIG, OUTPUT);
  pinMode(PIN_ECHO, INPUT);
  pinMode(PIN_LED_VERDE, OUTPUT);
  pinMode(PIN_LED_AMARELO, OUTPUT);
  pinMode(PIN_LED_VERMELHO, OUTPUT);

  Serial.println(F("Monitor de distancia HC-SR04 iniciado."));
}

void loop() {
  float distanciaCm = medirDistanciaCm();
  atualizarIndicadores(distanciaCm);

  if (distanciaCm < 0.0f) {
    Serial.println(F("Distancia: fora de alcance"));
  } else {
    Serial.print(F("Distancia: "));
    Serial.print(distanciaCm, 1);
    Serial.println(F(" cm"));
  }

  delay(150);
}
