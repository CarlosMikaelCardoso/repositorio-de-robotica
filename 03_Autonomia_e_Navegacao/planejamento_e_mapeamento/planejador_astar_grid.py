"""Planejador de caminho A* (A-Star) em grade de ocupacao 2D para robotica movel."""

from __future__ import annotations

import heapq
import math
from typing import Iterable

Coordenada = tuple[int, int]
MOVIMENTOS_8_DIRECOES: tuple[tuple[int, int, float], ...] = (
    (-1, 0, 1.0),
    (1, 0, 1.0),
    (0, -1, 1.0),
    (0, 1, 1.0),
    (-1, -1, math.sqrt(2.0)),
    (-1, 1, math.sqrt(2.0)),
    (1, -1, math.sqrt(2.0)),
    (1, 1, math.sqrt(2.0)),
)


def heuristica_euclidiana(a: Coordenada, b: Coordenada) -> float:
    return math.hypot(a[0] - b[0], a[1] - b[1])


def _celula_livre(grade: list[list[int]], celula: Coordenada) -> bool:
    linhas = len(grade)
    colunas = len(grade[0]) if linhas else 0
    r, c = celula
    return 0 <= r < linhas and 0 <= c < colunas and grade[r][c] == 0


def planejar_caminho_astar(
    grade: list[list[int]],
    inicio: Coordenada,
    objetivo: Coordenada,
) -> list[Coordenada] | None:
    """Retorna o caminho otimo entre inicio e objetivo em uma grade (0=livre, 1=obstaculo)."""
    if not _celula_livre(grade, inicio) or not _celula_livre(grade, objetivo):
        return None

    fila: list[tuple[float, float, Coordenada]] = [(heuristica_euclidiana(inicio, objetivo), 0.0, inicio)]
    custo_g: dict[Coordenada, float] = {inicio: 0.0}
    origem: dict[Coordenada, Coordenada] = {}

    while fila:
        _, g_atual, atual = heapq.heappop(fila)
        if atual == objetivo:
            return _reconstruir_caminho(origem, atual)

        if g_atual > custo_g.get(atual, float("inf")):
            continue

        for dr, dc, peso in MOVIMENTOS_8_DIRECOES:
            vizinho = (atual[0] + dr, atual[1] + dc)
            if not _celula_livre(grade, vizinho):
                continue

            # Evita cortar quinas de obstaculos em movimentos diagonais
            if dr != 0 and dc != 0:
                if not (_celula_livre(grade, (atual[0] + dr, atual[1])) and _celula_livre(grade, (atual[0], atual[1] + dc))):
                    continue

            novo_g = g_atual + peso
            if novo_g < custo_g.get(vizinho, float("inf")):
                custo_g[vizinho] = novo_g
                origem[vizinho] = atual
                f_score = novo_g + heuristica_euclidiana(vizinho, objetivo)
                heapq.heappush(fila, (f_score, novo_g, vizinho))

    return None


def _reconstruir_caminho(
    origem: dict[Coordenada, Coordenada], atual: Coordenada
) -> list[Coordenada]:
    caminho = [atual]
    while atual in origem:
        atual = origem[atual]
        caminho.append(atual)
    caminho.reverse()
    return caminho


def renderizar_mapa_ascii(
    grade: list[list[int]],
    caminho: Iterable[Coordenada],
    inicio: Coordenada,
    objetivo: Coordenada,
) -> str:
    conjunto_caminho = set(caminho)
    linhas_texto: list[str] = []
    for r, linha in enumerate(grade):
        simbolos: list[str] = []
        for c, celula in enumerate(linha):
            pos = (r, c)
            if pos == inicio:
                simbolos.append("S")
            elif pos == objetivo:
                simbolos.append("G")
            elif pos in conjunto_caminho:
                simbolos.append("*")
            elif celula == 1:
                simbolos.append("#")
            else:
                simbolos.append(".")
        linhas_texto.append(" ".join(simbolos))
    return "\n".join(linhas_texto)


def main() -> None:
    grade = [
        [0, 0, 0, 0, 1, 0, 0, 0, 0, 0],
        [0, 1, 1, 0, 1, 0, 1, 1, 1, 0],
        [0, 0, 0, 0, 1, 0, 0, 0, 1, 0],
        [1, 1, 1, 0, 1, 1, 1, 0, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 1, 0],
        [0, 1, 1, 1, 1, 1, 0, 1, 1, 0],
        [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    ]
    inicio = (0, 0)
    objetivo = (0, 9)
    caminho = planejar_caminho_astar(grade, inicio, objetivo)
    if caminho is None:
        raise RuntimeError("Nenhum caminho encontrado na grade de demonstracao.")

    print(f"Caminho A* encontrado com {len(caminho)} celulas:")
    print(renderizar_mapa_ascii(grade, caminho, inicio, objetivo))


if __name__ == "__main__":
    main()
