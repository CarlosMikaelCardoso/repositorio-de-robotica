/*
 * Projeto 04 - Robo Controlado por Bluetooth (HC-05) com Failsafe
 * Aceita comandos simultaneamente via SoftwareSerial (HC-05) e USB Serial.
 */

#include <SoftwareSerial.h>

const uint8_t PIN_BT_RX = 2;
const uint8_t PIN_BT_TX = 3;

const uint8_t PIN_ENA = 5;
const uint8_t PIN_IN1 = 6;
const uint8_t PIN_IN2 = 7;
const uint8_t PIN_IN3 = 8;
const uint8_t PIN_IN4 = 9;
const uint8_t PIN_ENB = 10;

const unsigned long TIMEOUT_FAILSAFE_MS = 800UL;

SoftwareSerial bluetooth(PIN_BT_RX, PIN_BT_TX);

int velocidadeAtual = 180;
unsigned long ultimoComandoMs = 0;
bool emMovimento = false;

void acionarMotor(uint8_t pinPwm, uint8_t pinA, uint8_t pinB, int velocidade) {
  int pwm = constrain(abs(velocidade), 0, 255);
  digitalWrite(pinA, velocidade > 0 ? HIGH : LOW);
  digitalWrite(pinB, velocidade < 0 ? HIGH : LOW);
  analogWrite(pinPwm, pwm);
}

void moverRobo(int velEsq, int velDir) {
  acionarMotor(PIN_ENA, PIN_IN1, PIN_IN2, velEsq);
  acionarMotor(PIN_ENB, PIN_IN3, PIN_IN4, velDir);
  emMovimento = (velEsq != 0 || velDir != 0);
}

void executarComando(char cmd) {
  ultimoComandoMs = millis();

  if (cmd >= '1' && cmd <= '9') {
    int nivel = cmd - '0';
    velocidadeAtual = map(nivel, 1, 9, 80, 255);
    Serial.print(F("Velocidade ajustada: "));
    Serial.println(velocidadeAtual);
    return;
  }

  switch (cmd) {
    case 'F':
    case 'f':
      moverRobo(velocidadeAtual, velocidadeAtual);
      break;
    case 'B':
    case 'b':
      moverRobo(-velocidadeAtual, -velocidadeAtual);
      break;
    case 'L':
    case 'l':
      moverRobo(-velocidadeAtual, velocidadeAtual);
      break;
    case 'R':
    case 'r':
      moverRobo(velocidadeAtual, -velocidadeAtual);
      break;
    case 'S':
    case 's':
      moverRobo(0, 0);
      break;
    default:
      break;
  }
}

void setup() {
  Serial.begin(9600);
  bluetooth.begin(9600);

  pinMode(PIN_ENA, OUTPUT);
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  pinMode(PIN_IN3, OUTPUT);
  pinMode(PIN_IN4, OUTPUT);
  pinMode(PIN_ENB, OUTPUT);

  moverRobo(0, 0);
  Serial.println(F("Robo Bluetooth pronto (comandos: F, B, L, R, S, 1..9)."));
}

void loop() {
  if (bluetooth.available() > 0) {
    executarComando(static_cast<char>(bluetooth.read()));
  }

  if (Serial.available() > 0) {
    executarComando(static_cast<char>(Serial.read()));
  }

  if (emMovimento && (millis() - ultimoComandoMs) > TIMEOUT_FAILSAFE_MS) {
    moverRobo(0, 0);
    Serial.println(F("Failsafe acionado: motores interrompidos por timeout."));
  }
}
