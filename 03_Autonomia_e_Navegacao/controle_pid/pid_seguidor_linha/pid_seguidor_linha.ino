/*
 * Controlador PID para Seguidor de Linha com Barra de 5 Sensores IR (A0..A4)
 * Inclui media ponderada de posicao, calculo em intervalo fixo (dt) e anti-windup.
 */

const uint8_t NUM_SENSORES = 5;
const uint8_t PINOS_SENSORES[NUM_SENSORES] = {A0, A1, A2, A3, A4};
const int8_t PESOS_SENSORES[NUM_SENSORES] = {-2, -1, 0, 1, 2};

const uint8_t PIN_ENA = 5;
const uint8_t PIN_IN1 = 6;
const uint8_t PIN_IN2 = 7;
const uint8_t PIN_IN3 = 8;
const uint8_t PIN_IN4 = 9;
const uint8_t PIN_ENB = 10;

// Limiar analogico para distinguir linha preta (valor alto em modulo TCRT5000 tipico)
const int LIMIAR_LINHA_ADC = 600;
const int VELOCIDADE_BASE = 150;
const unsigned long PERIODO_CONTROLE_MS = 10;

// Ganhos PID iniciais (ajustar conforme pista e motores)
const float KP = 38.0f;
const float KI = 0.8f;
const float KD = 18.0f;
const float LIMITE_INTEGRAL = 60.0f;

float integralAcumulada = 0.0f;
float erroAnterior = 0.0f;
float ultimoErroValido = 0.0f;
unsigned long ultimoCicloMs = 0;

void acionarMotor(uint8_t pinPwm, uint8_t pinA, uint8_t pinB, int velocidade) {
  int pwm = constrain(abs(velocidade), 0, 255);
  digitalWrite(pinA, velocidade > 0 ? HIGH : LOW);
  digitalWrite(pinB, velocidade < 0 ? HIGH : LOW);
  analogWrite(pinPwm, pwm);
}

void definirMotores(int velEsquerda, int velDireita) {
  acionarMotor(PIN_ENA, PIN_IN1, PIN_IN2, velEsquerda);
  acionarMotor(PIN_ENB, PIN_IN3, PIN_IN4, velDireita);
}

float calcularErroPosicao() {
  long somaPonderada = 0;
  int sensoresAtivos = 0;

  for (uint8_t i = 0; i < NUM_SENSORES; ++i) {
    int leitura = analogRead(PINOS_SENSORES[i]);
    if (leitura >= LIMIAR_LINHA_ADC) {
      somaPonderada += PESOS_SENSORES[i];
      sensoresAtivos++;
    }
  }

  if (sensoresAtivos == 0) {
    // Linha perdida temporariamente: mantem sinal da ultima direcao conhecida
    return (ultimoErroValido >= 0.0f) ? 2.5f : -2.5f;
  }

  float erro = static_cast<float>(somaPonderada) / static_cast<float>(sensoresAtivos);
  ultimoErroValido = erro;
  return erro;
}

float atualizarPid(float erro, float dtSegundos) {
  integralAcumulada += erro * dtSegundos;
  integralAcumulada = constrain(integralAcumulada, -LIMITE_INTEGRAL, LIMITE_INTEGRAL);

  float derivada = (erro - erroAnterior) / dtSegundos;
  erroAnterior = erro;

  return (KP * erro) + (KI * integralAcumulada) + (KD * derivada);
}

void setup() {
  Serial.begin(115200);
  pinMode(PIN_ENA, OUTPUT);
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_IN3, OUTPUT);
  pinMode(PIN_IN4, OUTPUT);
  pinMode(PIN_ENB, OUTPUT);

  definirMotores(0, 0);
  ultimoCicloMs = millis();
}

void loop() {
  unsigned long agora = millis();
  if ((agora - ultimoCicloMs) < PERIODO_CONTROLE_MS) {
    return;
  }

  float dtSegundos = static_cast<float>(agora - ultimoCicloMs) / 1000.0f;
  ultimoCicloMs = agora;

  float erro = calcularErroPosicao();
  float correcao = atualizarPid(erro, dtSegundos);

  int velEsquerda = constrain(static_cast<int>(VELOCIDADE_BASE + correcao), -255, 255);
  int velDireita = constrain(static_cast<int>(VELOCIDADE_BASE - correcao), -255, 255);
  definirMotores(velEsquerda, velDireita);
}
