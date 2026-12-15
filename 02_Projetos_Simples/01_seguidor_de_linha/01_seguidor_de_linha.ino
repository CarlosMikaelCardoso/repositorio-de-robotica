/*
 * Projeto 01 - Robo Seguidor de Linha Basico (2x TCRT5000 + L298N)
 */

const uint8_t PIN_IR_ESQ = 2;
const uint8_t PIN_IR_DIR = 3;

const uint8_t PIN_ENA = 5;
const uint8_t PIN_IN1 = 6;
const uint8_t PIN_IN2 = 7;
const uint8_t PIN_IN3 = 8;
const uint8_t PIN_IN4 = 9;
const uint8_t PIN_ENB = 10;

// Muitos modulos TCRT5000 retornam HIGH sobre superficie preta (baixa reflexao).
// Ajuste para LOW caso o modulo utilizado possua logica invertida.
const uint8_t LINHA_NIVEL_LOGICO = HIGH;

const int VELOCIDADE_RETA = 155;
const int VELOCIDADE_CURVA_EXTERNA = 165;
const int VELOCIDADE_CURVA_INTERNA = -90;

void acionarMotor(uint8_t pinPwm, uint8_t pinA, uint8_t pinB, int velocidade) {
  int pwm = constrain(abs(velocidade), 0, 255);

  if (velocidade > 0) {
    digitalWrite(pinA, HIGH);
    digitalWrite(pinB, LOW);
  } else if (velocidade < 0) {
    digitalWrite(pinA, LOW);
    digitalWrite(pinB, HIGH);
  } else {
    digitalWrite(pinA, LOW);
    digitalWrite(pinB, LOW);
  }

  analogWrite(pinPwm, pwm);
}

void definirMotores(int velEsquerda, int velDireita) {
  acionarMotor(PIN_ENA, PIN_IN1, PIN_IN2, velEsquerda);
  acionarMotor(PIN_ENB, PIN_IN3, PIN_IN4, velDireita);
}

void setup() {
  pinMode(PIN_IR_ESQ, INPUT);
  pinMode(PIN_IR_DIR, INPUT);

  pinMode(PIN_ENA, OUTPUT);
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_IN3, OUTPUT);
  pinMode(PIN_IN4, OUTPUT);
  pinMode(PIN_ENB, OUTPUT);

  definirMotores(0, 0);
}

void loop() {
  bool esquerdaNaLinha = (digitalRead(PIN_IR_ESQ) == LINHA_NIVEL_LOGICO);
  bool direitaNaLinha = (digitalRead(PIN_IR_DIR) == LINHA_NIVEL_LOGICO);

  if (!esquerdaNaLinha && !direitaNaLinha) {
    definirMotores(VELOCIDADE_RETA, VELOCIDADE_RETA);
    return;
  }

  if (esquerdaNaLinha && !direitaNaLinha) {
    // Desvio para a esquerda: reduz roda esquerda e acelera direita
    definirMotores(VELOCIDADE_CURVA_INTERNA, VELOCIDADE_CURVA_EXTERNA);
    return;
  }

  if (!esquerdaNaLinha && direitaNaLinha) {
    // Desvio para a direita: acelera roda esquerda e reduz direita
    definirMotores(VELOCIDADE_CURVA_EXTERNA, VELOCIDADE_CURVA_INTERNA);
    return;
  }

  // Ambos os sensores sobre linha (cruzamento ou marca de parada)
  definirMotores(0, 0);
}
