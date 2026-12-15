/*
 * Exemplo TinyML para ESP32 - Classificacao de Estados de IMU
 * Executa inferencia de uma MLP (6 -> 8 -> 3) com normalizacao Z-score e Softmax.
 */

#include <Arduino.h>
#include <math.h>
#include "modelo_pesos.h"

struct ResultadoInferencia {
  int classeId;
  float probabilidades[MODELO_NUM_CLASSES];
  unsigned long latenciaUs;
};

ResultadoInferencia executarInferencia(const float entrada[MODELO_NUM_ENTRADAS]) {
  unsigned long inicioUs = micros();

  float oculta[MODELO_NUM_OCULTOS];
  for (int j = 0; j < MODELO_NUM_OCULTOS; ++j) {
    float soma = MODELO_B1[j];
    for (int i = 0; i < MODELO_NUM_ENTRADAS; ++i) {
      float normalizado = (entrada[i] - MODELO_MEDIA[i]) / MODELO_DESVIO[i];
      soma += normalizado * MODELO_W1[i][j];
    }
    oculta[j] = (soma > 0.0f) ? soma : 0.0f;  // ReLU
  }

  float logits[MODELO_NUM_CLASSES];
  float maxLogit = -1e30f;
  for (int k = 0; k < MODELO_NUM_CLASSES; ++k) {
    float soma = MODELO_B2[k];
    for (int j = 0; j < MODELO_NUM_OCULTOS; ++j) {
      soma += oculta[j] * MODELO_W2[j][k];
    }
    logits[k] = soma;
    if (soma > maxLogit) {
      maxLogit = soma;
    }
  }

  ResultadoInferencia res;
  float somaExp = 0.0f;
  for (int k = 0; k < MODELO_NUM_CLASSES; ++k) {
    res.probabilidades[k] = expf(logits[k] - maxLogit);
    somaExp += res.probabilidades[k];
  }

  res.classeId = 0;
  for (int k = 0; k < MODELO_NUM_CLASSES; ++k) {
    res.probabilidades[k] /= somaExp;
    if (res.probabilidades[k] > res.probabilidades[res.classeId]) {
      res.classeId = k;
    }
  }

  res.latenciaUs = micros() - inicioUs;
  return res;
}

void imprimirResultado(const char* etiquetaTeste, const ResultadoInferencia& res) {
  Serial.print(F("["));
  Serial.print(etiquetaTeste);
  Serial.print(F("] Classe: "));
  Serial.print(MODELO_CLASSES[res.classeId]);
  Serial.print(F(" (confianca="));
  Serial.print(res.probabilidades[res.classeId] * 100.0f, 1);
  Serial.print(F("%, latencia="));
  Serial.print(res.latenciaUs);
  Serial.println(F(" us)"));
}

bool parsearLinhaCsv(const String& linha, float saida[MODELO_NUM_ENTRADAS]) {
  int inicio = 0;
  for (int i = 0; i < MODELO_NUM_ENTRADAS; ++i) {
    int virgula = linha.indexOf(',', inicio);
    if (virgula == -1 && i < MODELO_NUM_ENTRADAS - 1) {
      return false;
    }
    String token = (virgula == -1) ? linha.substring(inicio) : linha.substring(inicio, virgula);
    token.trim();
    if (token.length() == 0) {
      return false;
    }
    saida[i] = token.toFloat();
    inicio = virgula + 1;
  }
  return true;
}

void setup() {
  Serial.begin(115200);
  delay(300);
  Serial.println(F("TinyML ESP32 - Classificador de IMU iniciado."));

  const float amostraRepouso[MODELO_NUM_ENTRADAS] = {0.01f, -0.01f, 1.00f, 0.03f, 0.02f, 0.04f};
  const float amostraVibracao[MODELO_NUM_ENTRADAS] = {0.02f, -0.03f, 0.95f, 0.39f, 0.36f, 0.43f};
  const float amostraInclinacao[MODELO_NUM_ENTRADAS] = {0.74f, 0.44f, 0.40f, 0.10f, 0.11f, 0.12f};

  imprimirResultado("Teste 1 - Repouso", executarInferencia(amostraRepouso));
  imprimirResultado("Teste 2 - Vibracao", executarInferencia(amostraVibracao));
  imprimirResultado("Teste 3 - Inclinacao", executarInferencia(amostraInclinacao));
  Serial.println(F("Envie 6 features separadas por virgula via Serial para nova inferencia."));
}

void loop() {
  if (!Serial.available()) {
    return;
  }

  String linha = Serial.readStringUntil('\n');
  linha.trim();
  if (linha.length() == 0) {
    return;
  }

  float features[MODELO_NUM_ENTRADAS];
  if (!parsearLinhaCsv(linha, features)) {
    Serial.println(F("Formato invalido. Esperado: ax_mean,ay_mean,az_mean,ax_std,ay_std,az_std"));
    return;
  }

  imprimirResultado("Serial", executarInferencia(features));
}
