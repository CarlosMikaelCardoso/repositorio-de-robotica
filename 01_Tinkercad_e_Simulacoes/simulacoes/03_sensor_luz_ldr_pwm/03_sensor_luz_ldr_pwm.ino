/*
 * Simulacao 03 - Controle Automatico de Iluminacao com LDR e PWM (Arduino Uno)
 */

const uint8_t PIN_LDR = A0;
const uint8_t PIN_LED_PWM = 9;

const float ALPHA_FILTRO = 0.20f;
const int ADC_ESCURO = 150;
const int ADC_CLARO = 850;
const unsigned long INTERVALO_LOG_MS = 400;

float leituraFiltrada = 512.0f;
unsigned long ultimoLogMs = 0;

int calcularBrilhoPwm(float adcSuavizado) {
  int limitado = constrain(static_cast<int>(adcSuavizado), ADC_ESCURO, ADC_CLARO);
  // Menos luz (ADC baixo) -> maior brilho PWM
  return map(limitado, ADC_ESCURO, ADC_CLARO, 255, 0);
}

void setup() {
  Serial.begin(9600);
  pinMode(PIN_LED_PWM, OUTPUT);
  leituraFiltrada = static_cast<float>(analogRead(PIN_LDR));
  Serial.println(F("Simulacao LDR + PWM iniciada."));
}

void loop() {
  int leituraBruta = analogRead(PIN_LDR);
  leituraFiltrada = (ALPHA_FILTRO * leituraBruta) + ((1.0f - ALPHA_FILTRO) * leituraFiltrada);

  int pwm = calcularBrilhoPwm(leituraFiltrada);
  analogWrite(PIN_LED_PWM, pwm);

  unsigned long agora = millis();
  if (agora - ultimoLogMs >= INTERVALO_LOG_MS) {
    ultimoLogMs = agora;
    Serial.print(F("LDR filtrado: "));
    Serial.print(static_cast<int>(leituraFiltrada));
    Serial.print(F(" | PWM LED: "));
    Serial.println(pwm);
  }

  delay(25);
}
