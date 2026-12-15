/*
 * Projeto 05 - Leitura de MPU-6050 via I2C (Wire.h) + Filtro Complementar
 * Estima angulos pitch e roll sem bibliotecas externas.
 */

#include <Wire.h>
#include <math.h>

const uint8_t MPU6050_ADDR = 0x68;
const uint8_t REG_PWR_MGMT_1 = 0x6B;
const uint8_t REG_ACCEL_XOUT_H = 0x3B;

const float ESCALA_ACCEL_LSB_POR_G = 16384.0f;      // +/- 2g padrao
const float ESCALA_GYRO_LSB_POR_DPS = 131.0f;       // +/- 250 graus/s padrao
const float ALPHA_COMPLEMENTAR = 0.96f;
const float RAD_PARA_GRAUS = 57.2957795f;

struct DadosImu {
  float axG;
  float ayG;
  float azG;
  float gxDps;
  float gyDps;
  float gzDps;
};

float anguloPitch = 0.0f;
float anguloRoll = 0.0f;
unsigned long ultimoInstanteUs = 0;
unsigned long ultimoLogMs = 0;

bool inicializarMpu6050() {
  Wire.beginTransmission(MPU6050_ADDR);
  Wire.write(REG_PWR_MGMT_1);
  Wire.write(0x00);  // Acorda o sensor do modo sleep
  return Wire.endTransmission() == 0;
}

bool lerSensorImu(DadosImu& dados) {
  Wire.beginTransmission(MPU6050_ADDR);
  Wire.write(REG_ACCEL_XOUT_H);
  if (Wire.endTransmission(false) != 0) {
    return false;
  }

  const uint8_t bytesSolicitados = 14;
  if (Wire.requestFrom(MPU6050_ADDR, bytesSolicitados, static_cast<uint8_t>(true)) != bytesSolicitados) {
    return false;
  }

  int16_t rawAx = (Wire.read() << 8) | Wire.read();
  int16_t rawAy = (Wire.read() << 8) | Wire.read();
  int16_t rawAz = (Wire.read() << 8) | Wire.read();
  (void)Wire.read();  // Temperatura (MSB)
  (void)Wire.read();  // Temperatura (LSB)
  int16_t rawGx = (Wire.read() << 8) | Wire.read();
  int16_t rawGy = (Wire.read() << 8) | Wire.read();
  int16_t rawGz = (Wire.read() << 8) | Wire.read();

  dados.axG = static_cast<float>(rawAx) / ESCALA_ACCEL_LSB_POR_G;
  dados.ayG = static_cast<float>(rawAy) / ESCALA_ACCEL_LSB_POR_G;
  dados.azG = static_cast<float>(rawAz) / ESCALA_ACCEL_LSB_POR_G;
  dados.gxDps = static_cast<float>(rawGx) / ESCALA_GYRO_LSB_POR_DPS;
  dados.gyDps = static_cast<float>(rawGy) / ESCALA_GYRO_LSB_POR_DPS;
  dados.gzDps = static_cast<float>(rawGz) / ESCALA_GYRO_LSB_POR_DPS;
  return true;
}

void setup() {
  Serial.begin(115200);
  Wire.begin();

  if (!inicializarMpu6050()) {
    Serial.println(F("Aviso: MPU-6050 nao respondeu no endereco 0x68. Verifique SDA/SCL."));
  } else {
    Serial.println(F("MPU-6050 inicializado com sucesso."));
  }

  ultimoInstanteUs = micros();
}

void loop() {
  DadosImu imu;
  if (!lerSensorImu(imu)) {
    delay(200);
    return;
  }

  unsigned long agoraUs = micros();
  float dt = static_cast<float>(agoraUs - ultimoInstanteUs) / 1000000.0f;
  ultimoInstanteUs = agoraUs;

  float rollAccel = atan2f(imu.ayG, imu.azG) * RAD_PARA_GRAUS;
  float pitchAccel = atan2f(-imu.axG, sqrtf(imu.ayG * imu.ayG + imu.azG * imu.azG)) * RAD_PARA_GRAUS;

  anguloRoll = ALPHA_COMPLEMENTAR * (anguloRoll + imu.gxDps * dt) + (1.0f - ALPHA_COMPLEMENTAR) * rollAccel;
  anguloPitch = ALPHA_COMPLEMENTAR * (anguloPitch + imu.gyDps * dt) + (1.0f - ALPHA_COMPLEMENTAR) * pitchAccel;

  unsigned long agoraMs = millis();
  if (agoraMs - ultimoLogMs >= 100) {
    ultimoLogMs = agoraMs;
    Serial.print(F("Pitch: "));
    Serial.print(anguloPitch, 2);
    Serial.print(F(" deg | Roll: "));
    Serial.print(anguloRoll, 2);
    Serial.println(F(" deg"));
  }
}
