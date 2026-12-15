/*
 * Projeto 02 - Robo de Desvio de Obstaculos (HC-SR04 + L298N)
 */

const uint8_t PIN_TRIG = 11;
const uint8_t PIN_ECHO = 12;

const uint8_t PIN_ENA = 5;
const uint8_t PIN_IN1 = 6;
const uint8_t PIN_IN2 = 7;
const uint8_t PIN_IN3 = 8;
const uint8_t PIN_IN4 = 9;
const uint8_t PIN_ENB = 10;

const float DISTANCIA_SEGURA_CM = 25.0f;
const float DISTANCIA_MAXIMA_CM = 300.0f;
const unsigned long TIMEOUT_ECHO_US = 25000UL;
const int VELOCIDADE_CRUZEIRO = 150;
const int VELOCIDADE_MANOBRA = 140;

bool girarParaDireita = true;

void acionarMotor(uint8_t pinPwm, uint8_t pinA, uint8_t pinB, int velocidade) {
  int pwm = constrain(abs(velocidade), 0, 255);
  digitalWrite(pinA, velocidade > 0 ? HIGH : LOW);
  digitalWrite(pinB, velocidade < 0 ? HIGH : LOW);
  analogWrite(pinPwm, pwm);
}

void moverRobo(int velEsquerda, int velDireita) {
  acionarMotor(PIN_ENA, PIN_IN1, PIN_IN2, velEsquerda);
  acionarMotor(PIN_ENB, PIN_IN3, PIN_IN4, velDireita);
}

float lerDistanciaUnicaCm() {
  digitalWrite(PIN_TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(PIN_TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(PIN_TRIG, LOW);

  unsigned long duracaoUs = pulseIn(PIN_ECHO, HIGH, TIMEOUT_ECHO_US);
  if (duracaoUs == 0) {
    return DISTANCIA_MAXIMA_CM;
  }

  return (static_cast<float>(duracaoUs) * 0.0343f) / 2.0f;
}

float medianaDeTres(float a, float b, float c) {
  if ((a <= b && b <= c) || (c <= b && b <= a)) {
    return b;
  }
  if ((b <= a && a <= c) || (c <= a && a <= b)) {
    return a;
  }
  return c;
}

float lerDistanciaFiltradaCm() {
  float d1 = lerDistanciaUnicaCm();
  delay(12);
  float d2 = lerDistanciaUnicaCm();
  delay(12);
  float d3 = lerDistanciaUnicaCm();
  return medianaDeTres(d1, d2, d3);
}

void executarManobraDesvio() {
  // Parada breve para reduzir pico de corrente na inversao
  moverRobo(0, 0);
  delay(120);

  // Recuo curto
  moverRobo(-VELOCIDADE_MANOBRA, -VELOCIDADE_MANOBRA);
  delay(350);

  // Giro sobre o proprio eixo alternando sentido
  if (girarParaDireita) {
    moverRobo(VELOCIDADE_MANOBRA, -VELOCIDADE_MANOBRA);
  } else {
    moverRobo(-VELOCIDADE_MANOBRA, VELOCIDADE_MANOBRA);
  }
  delay(420);

  girarParaDireita = !girarParaDireita;
  moverRobo(0, 0);
  delay(100);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_TRIG, OUTPUT);
  pinMode(PIN_ECHO, INPUT);

  pinMode(PIN_ENA, OUTPUT);
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_IN3, OUTPUT);
  pinMode(PIN_IN4, OUTPUT);
  pinMode(PIN_ENB, OUTPUT);

  moverRobo(0, 0);
  Serial.println(F("Robo de desvio ultrassonico pronto."));
}

void loop() {
  float distanciaCm = lerDistanciaFiltradaCm();

  if (distanciaCm < DISTANCIA_SEGURA_CM) {
    Serial.print(F("Obstaculo a "));
    Serial.print(distanciaCm, 1);
    Serial.println(F(" cm. Executando desvio."));
    executarManobraDesvio();
    return;
  }

  moverRobo(VELOCIDADE_CRUZEIRO, VELOCIDADE_CRUZEIRO);
}
