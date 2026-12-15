# Guia Pratico: Fluxo de Trabalho com Edge Impulse

Procedimento estruturado para criar, validar e embarcar modelos de classificacao (IMU, audio ou visao leve) em ESP32 e Arduino usando o Edge Impulse.

## 1. Coleta e Rotulagem de Dados

- Defina uma taxa de amostragem constante (ex.: `50 Hz` ou `100 Hz` para acelerometro MPU6050).
- Colete janelas equilibradas entre todas as classes (minimo recomendado: 2 a 3 minutos por classe, divididos em 80% treino e 20% teste).
- Inclua sempre uma classe de fundo (`repouso` ou `desconhecido`) para reduzir falsos positivos em operacao real.

## 2. Design do Impulse (DSP + Classificador)

1. **Time Series Data**: configure o tamanho da janela (ex.: `1000 ms`) e o passo de deslizamento (`200 ms`).
2. **Bloco de Processamento (DSP)**:
   - Para sinais de vibracao/IMU: utilize **Spectral Analysis** (extrai RMS, picos de FFT e energia espectral).
   - Para audio/palavras-chave: utilize **MFCC** ou **MFE**.
3. **Bloco de Aprendizado**:
   - **Classification (Keras)** para problemas supervisionados.
   - **Anomaly Detection (K-means)** em paralelo para detectar padroes fora da distribuicao de treinamento.

## 3. Quantizacao e Analise de Memoria

Antes de exportar, compare a versao `Float32` contra `Quantized (int8)` na aba de avaliacao:
- A quantizacao `int8` reduz o uso de Flash e RAM em ate 4x com perda minima de acuracia (geralmente abaixo de 1% a 2%).
- Verifique se o tempo estimado de inferencia e inferior ao periodo de janela do sistema de controle.

## 4. Exportacao para Arduino IDE / ESP32

1. Na aba **Deployment**, selecione **Arduino library**.
2. Habilite **EON Compiler** (quando disponivel) para reduzir o overhead de RAM do interpretador.
3. Importe o arquivo `.zip` gerado na Arduino IDE (`Sketch -> Include Library -> Add .ZIP Library`) ou copie para o diretorio `libraries/` do `arduino-cli`.
4. Utilize o exemplo `static_buffer` gerado pela biblioteca para validar os resultados numericos antes de integrar o driver do sensor fisico.
