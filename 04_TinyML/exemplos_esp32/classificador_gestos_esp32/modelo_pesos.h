// Arquivo gerado automaticamente por treinamento/treinar_e_exportar_mlp.py
#ifndef MODELO_PESOS_H
#define MODELO_PESOS_H

constexpr int MODELO_NUM_ENTRADAS = 6;
constexpr int MODELO_NUM_OCULTOS = 8;
constexpr int MODELO_NUM_CLASSES = 3;

const char* const MODELO_CLASSES[MODELO_NUM_CLASSES] = {"repouso", "vibracao_anomala", "inclinacao_brusca"};

const float MODELO_MEDIA[6] = {-0.008496f, 0.012336f, 0.791070f, 0.177326f, 0.166571f, 0.198101f};
const float MODELO_DESVIO[6] = {0.416445f, 0.272681f, 0.290893f, 0.163764f, 0.147889f, 0.180426f};

const float MODELO_W1[6][8] = {
  {0.056826f, 0.427011f, -0.086165f, -0.431539f, -0.181537f, -0.728016f, -0.012076f, 0.442531f},
  {-0.174360f, -0.320051f, 0.405928f, 0.087356f, 0.181692f, -0.510860f, -0.320512f, 0.134615f},
  {-0.893200f, -0.699726f, -1.449969f, -0.463469f, -1.436104f, -0.404150f, 0.494863f, 0.683655f},
  {0.081690f, -0.049623f, -1.447422f, -0.234219f, -0.311361f, 0.099214f, -1.374815f, 0.610769f},
  {-0.567602f, -0.408219f, 0.626993f, -0.393363f, -0.303084f, 0.558241f, -0.879851f, 0.834327f},
  {0.062862f, 0.114723f, -0.683715f, 0.120962f, 0.469134f, -0.847830f, -0.029006f, 0.910054f}
};
const float MODELO_B1[8] = {0.070341f, 0.072829f, 0.125054f, -0.187529f, 0.224736f, 0.002623f, 0.283948f, 0.445905f};

const float MODELO_W2[8][3] = {
  {-0.472429f, 0.692444f, 0.840588f},
  {-0.700317f, -0.213019f, 0.639295f},
  {-0.203523f, -0.493245f, 0.910573f},
  {0.205722f, 0.433285f, 0.076047f},
  {-0.249246f, -0.525032f, 0.707827f},
  {-0.711203f, -0.453069f, 0.182925f},
  {1.353579f, -0.343363f, -0.649987f},
  {-0.978843f, 0.996457f, -1.087694f}
};
const float MODELO_B2[3] = {0.462986f, -0.293615f, -0.169371f};

#endif  // MODELO_PESOS_H
