/*
 * Simulacao 04 - Controle de Motor DC (Ponte H) via Monitor Serial
 * Comandos: F (frente), R (reverso), P (parar), V<0..255> (velocidade PWM).
 */

const uint8_t PIN_ENA = 5;
const uint8_t PIN_IN1 = 6;
const uint8_t PIN_IN2 = 7;

enum DirecaoMotor {
  DIR_PARADO,
  DIR_FRENTE,
  DIR_REVERSO
};

DirecaoMotor direcaoAtual = DIR_PARADO;
int velocidadePwm = 160;

void aplicarEstadoMotor() {
  if (direcaoAtual == DIR_FRENTE) {
    digitalWrite(PIN_IN1, HIGH);
    digitalWrite(PIN_IN2, LOW);
    analogWrite(PIN_ENA, velocidadePwm);
    return;
  }

  if (direcaoAtual == DIR_REVERSO) {
    digitalWrite(PIN_IN1, LOW);
    digitalWrite(PIN_IN2, HIGH);
    analogWrite(PIN_ENA, velocidadePwm);
    return;
  }

  digitalWrite(PIN_IN1, LOW);
  digitalWrite(PIN_IN2, LOW);
  analogWrite(PIN_ENA, 0);
}

void processarComando(String comando) {
  comando.trim();
  comando.toUpperCase();
  if (comando.length() == 0) {
    return;
  }

  char tipo = comando.charAt(0);
  if (tipo == 'F') {
    direcaoAtual = DIR_FRENTE;
    Serial.println(F("Direcao: FRENTE"));
  } else if (tipo == 'R') {
    direcaoAtual = DIR_REVERSO;
    Serial.println(F("Direcao: REVERSO"));
  } else if (tipo == 'P') {
    direcaoAtual = DIR_PARADO;
    Serial.println(F("Motor PARADO"));
  } else if (tipo == 'V') {
    int novaVel = constrain(comando.substring(1).toInt(), 0, 255);
    velocidadePwm = novaVel;
    Serial.print(F("Velocidade PWM ajustada para: "));
    Serial.println(velocidadePwm);
  } else {
    Serial.println(F("Comando desconhecido. Use F, R, P ou V<0..255>."));
    return;
  }

  aplicarEstadoMotor();
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_ENA, OUTPUT);
  pinMode(PIN_IN1, OUTPUT);
  pinMode(PIN_IN2, OUTPUT);
  aplicarEstadoMotor();

  Serial.println(F("Controle Serial de Ponte H pronto (F, R, P, V0..V255)."));
}

void loop() {
  if (!Serial.available()) {
    return;
  }

  String linha = Serial.readStringUntil('\n');
  processarComando(linha);
}
