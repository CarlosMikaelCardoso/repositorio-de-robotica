"""Estimador de erro lateral de faixa para robotica movel.

Utiliza OpenCV quando disponivel para leitura de arquivos de imagem/video e
oferece modo de demonstracao sintetica com NumPy puro para validacao rapida.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np


@dataclass(frozen=True)
class ResultadoDeteccao:
    encontrou_linha: bool
    centroide_x: float
    erro_normalizado: float
    area_pixels: int


def calcular_erro_faixa_em_cinza(
    quadro_cinza: np.ndarray,
    limiar_escuro: int = 80,
    fracao_inicio_roi: float = 0.65,
    area_minima_pixels: int = 50,
) -> ResultadoDeteccao:
    """Segmenta uma faixa escura na ROI inferior e retorna o erro lateral em [-1, 1]."""
    if quadro_cinza.ndim != 2:
        raise ValueError("O quadro de entrada deve ser bidimensional (escala de cinza).")

    altura, largura = quadro_cinza.shape
    linha_inicio = int(altura * fracao_inicio_roi)
    roi = quadro_cinza[linha_inicio:, :]

    mascara_faixa = roi < limiar_escuro
    area = int(np.count_nonzero(mascara_faixa))
    if area < area_minima_pixels:
        return ResultadoDeteccao(False, largura / 2.0, 0.0, area)

    _, colunas = np.nonzero(mascara_faixa)
    centroide_x = float(np.mean(colunas))
    meio = largura / 2.0
    erro_normalizado = (centroide_x - meio) / meio

    return ResultadoDeteccao(True, centroide_x, erro_normalizado, area)


def gerar_quadro_pista_sintetica(
    largura: int = 320,
    altura: int = 240,
    deslocamento_x_px: int = 40,
    largura_faixa_px: int = 28,
) -> np.ndarray:
    """Cria uma imagem sintetica de piso claro (230) com faixa escura (20)."""
    quadro = np.full((altura, largura), 230, dtype=np.uint8)
    centro = (largura // 2) + deslocamento_x_px
    inicio = max(0, centro - largura_faixa_px // 2)
    fim = min(largura, centro + largura_faixa_px // 2)
    quadro[:, inicio:fim] = 20
    return quadro


def processar_imagem_opencv(caminho_imagem: Path, limiar: int) -> ResultadoDeteccao:
    try:
        import cv2
    except ImportError as exc:
        raise RuntimeError(
            "opencv-python nao instalado. Instale com 'pip install opencv-python' "
            "ou execute com --demo-sintetico."
        ) from exc

    imagem = cv2.imread(str(caminho_imagem), cv2.IMREAD_GRAYSCALE)
    if imagem is None:
        raise FileNotFoundError(f"Nao foi possivel ler a imagem: {caminho_imagem}")

    suavizada = cv2.GaussianBlur(imagem, (5, 5), 0)
    return calcular_erro_faixa_em_cinza(suavizada, limiar_escuro=limiar)


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Detector de centroide de faixa para robotica.")
    parser.add_argument("--imagem", type=Path, help="Caminho para imagem da pista")
    parser.add_argument("--limiar", type=int, default=80, help="Limiar de intensidade escura (0-255)")
    parser.add_argument(
        "--demo-sintetico",
        action="store_true",
        help="Executa validacao com quadros sinteticos sem depender de OpenCV",
    )
    return parser.parse_args()


def main() -> None:
    args = _parse_args()

    if args.demo_sintetico or args.imagem is None:
        for deslocamento in (-60, 0, 48):
            quadro = gerar_quadro_pista_sintetica(deslocamento_x_px=deslocamento)
            resultado = calcular_erro_faixa_em_cinza(quadro, limiar_escuro=args.limiar)
            print(
                f"Deslocamento real={deslocamento:+4d} px | "
                f"Centroide={resultado.centroide_x:6.1f} px | "
                f"Erro normalizado={resultado.erro_normalizado:+.3f} | "
                f"Area={resultado.area_pixels} px"
            )
        return

    resultado = processar_imagem_opencv(args.imagem, args.limiar)
    print(f"Linha detectada: {resultado.encontrou_linha}")
    print(f"Centroide X: {resultado.centroide_x:.1f} px")
    print(f"Erro normalizado: {resultado.erro_normalizado:+.3f}")


if __name__ == "__main__":
    main()
