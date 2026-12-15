/*
 * TinyML Quantizado (INT8 + PROGMEM) no Arduino Uno (ATmega328P)
 * Classifica 3 estados de IMU mantendo os pesos na memoria Flash.
 */

#include <Arduino.h>
#include <avr/pgmspace.h>
#include "modelo_int8.h"

const char* nomeDaClasse(uint8_t classeId) {
  switch (classeId) {
    case 0:
      return "repouso";
    case 1:
      return "vibracao_anomala";
    case 2:
      return "inclinacao_brusca";
    default:
      return "desconhecida";
  }
}

uint8_t classificarAmostra(const float entrada[INT8_NUM_ENTRADAS], unsigned long& latenciaUs) {
  unsigned long inicioUs = micros();

  float oculta[INT8_NUM_OCULTOS];
  for (uint8_t j = 0; j < INT8_NUM_OCULTOS; ++j) {
    float soma = pgm_read_float(&INT8_B1[j]);
    for (uint8_t i = 0; i < INT8_NUM_ENTRADAS; ++i) {
      float media = pgm_read_float(&INT8_MEDIA[i]);
      float desvio = pgm_read_float(&INT8_DESVIO[i]);
      float normalizado = (entrada[i] - media) / desvio;
      int8_t pesoQ = static_cast<int8_t>(pgm_read_byte(&INT8_W1[i][j]));
      soma += normalizado * (static_cast<float>(pesoQ) * INT8_ESCALA_W1);
    }
    oculta[j] = (soma > 0.0f) ? soma : 0.0f;
  }

  uint8_t melhorClasse = 0;
  float melhorLogit = -1e30f;

  for (uint8_t k = 0; k < INT8_NUM_CLASSES; ++k) {
    float soma = pgm_read_float(&INT8_B2[k]);
    for (uint8_t j = 0; j < INT8_NUM_OCULTOS; ++j) {
      int8_t pesoQ = static_cast<int8_t>(pgm_read_byte(&INT8_W2[j][k]));
      soma += oculta[j] * (static_cast<float>(pesoQ) * INT8_ESCALA_W2);
    }
    if (soma > melhorLogit) {
      melhorLogit = soma;
      melhorClasse = k;
    }
  }

  latenciaUs = micros() - inicioUs;
  return melhorClasse;
}

void executarTeste(const __FlashStringHelper* rotulo, const float amostra[INT8_NUM_ENTRADAS]) {
  unsigned long latenciaUs = 0;
  uint8_t classe = classificarAmostra(amostra, latenciaUs);
  Serial.print(rotulo);
  Serial.print(F(" -> "));
  Serial.print(nomeDaClasse(classe));
  Serial.print(F(" ("));
  Serial.print(latenciaUs);
  Serial.println(F(" us)"));
}

void setup() {
  Serial.begin(9600);
  Serial.println(F("TinyML INT8 (PROGMEM) no Arduino Uno iniciado."));

  const float testeRepouso[INT8_NUM_ENTRADAS] = {0.01f, -0.02f, 1.01f, 0.03f, 0.02f, 0.03f};
  const float testeVibracao[INT8_NUM_ENTRADAS] = {0.03f, -0.01f, 0.94f, 0.40f, 0.35f, 0.41f};
  const float testeInclinacao[INT8_NUM_ENTRADAS] = {-0.75f, 0.42f, 0.41f, 0.12f, 0.10f, 0.11f};

  executarTeste(F("Amostra 1 (Repouso)"), testeRepouso);
  executarTeste(F("Amostra 2 (Vibracao)"), testeVibracao);
  executarTeste(F("Amostra 3 (Inclinacao)"), testeInclinacao);
}

void loop() {
  // Em producao, substituir por janelas reais coletadas de um MPU-6050 via I2C.
  delay(5000);
}
