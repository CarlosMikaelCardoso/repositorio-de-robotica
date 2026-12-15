# Visao Computacional para Seguimento de Faixa

Pipeline de processamento de imagem para estimar o erro lateral de uma linha escura em relacao ao centro optico da camera, gerando um sinal normalizado em `[-1.0, +1.0]` pronto para alimentar um controlador PID ou um no ROS 2.

## Etapas do Pipeline

1. **Regiao de Interesse (ROI)**: recorta o terco inferior do quadro (pista imediatamente a frente do robo), reduzindo ruido de fundo e custo computacional.
2. **Pre-processamento**: conversao para escala de cinza e suavizacao espacial.
3. **Limiarizacao (Thresholding)**: segmentacao binaria da faixa escura sobre piso claro.
4. **Momento de Area / Centroide**: calculo da coordenada horizontal media `cx` dos pixels pertencentes a linha e conversao para erro normalizado:

```text
erro_normalizado = (cx - largura / 2) / (largura / 2)
```

## Execucao

Com OpenCV instalado (`pip install opencv-python`), e possivel processar uma imagem ou webcam:

```bash
python3 detector_linha_opencv.py --imagem caminho/para/pista.png
```

Sem camera ou OpenCV instalado, execute o modo de validacao sintetica (usa apenas `numpy`):

```bash
python3 detector_linha_opencv.py --demo-sintetico
```
