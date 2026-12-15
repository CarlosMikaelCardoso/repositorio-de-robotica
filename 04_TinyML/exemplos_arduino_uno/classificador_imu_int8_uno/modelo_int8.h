// Gerado automaticamente por treinamento/quantizar_int8_e_comparar.py
#ifndef MODELO_INT8_H
#define MODELO_INT8_H

#include <Arduino.h>
#include <avr/pgmspace.h>

const uint8_t INT8_NUM_ENTRADAS = 6;
const uint8_t INT8_NUM_OCULTOS = 8;
const uint8_t INT8_NUM_CLASSES = 3;

const float INT8_ESCALA_W1 = 0.01141708f;
const float INT8_ESCALA_W2 = 0.01065810f;

const float INT8_MEDIA[6] PROGMEM = {-0.008496f, 0.012336f, 0.791070f, 0.177326f, 0.166571f, 0.198101f};
const float INT8_DESVIO[6] PROGMEM = {0.416445f, 0.272681f, 0.290893f, 0.163764f, 0.147889f, 0.180426f};

const int8_t INT8_W1[6][8] PROGMEM = {
  {5, 37, -8, -38, -16, -64, -1, 39},
  {-15, -28, 36, 8, 16, -45, -28, 12},
  {-78, -61, -127, -41, -126, -35, 43, 60},
  {7, -4, -127, -21, -27, 9, -120, 53},
  {-50, -36, 55, -34, -27, 49, -77, 73},
  {6, 10, -60, 11, 41, -74, -3, 80}
};
const float INT8_B1[8] PROGMEM = {0.070341f, 0.072829f, 0.125054f, -0.187529f, 0.224736f, 0.002623f, 0.283948f, 0.445905f};

const int8_t INT8_W2[8][3] PROGMEM = {
  {-44, 65, 79},
  {-66, -20, 60},
  {-19, -46, 85},
  {19, 41, 7},
  {-23, -49, 66},
  {-67, -43, 17},
  {127, -32, -61},
  {-92, 93, -102}
};
const float INT8_B2[3] PROGMEM = {0.462986f, -0.293615f, -0.169371f};

#endif  // MODELO_INT8_H
