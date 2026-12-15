# Planejamento Global, Estimacao de Estado e Cinematica

Algoritmos classicos de navegacao autonoma implementados em Python para estudo pratico de mapas de ocupacao, fusao sensorial e cinematica de robos diferenciais.

## Modulos Disponiveis

| Arquivo | Algoritmo / Tema | Saida Principal |
| --- | --- | --- |
| [planejador_astar_grid.py](planejador_astar_grid.py) | Busca heuristica A* (A-Star) em grade de ocupacao 2D | Menor caminho livre de obstaculos com mapa ASCII no terminal |
| [filtro_kalman_1d.py](filtro_kalman_1d.py) | Filtro de Kalman 1D (posicao + velocidade) | Reducao de ruido (RMSE bruto vs RMSE filtrado) |
| [cinematica_diferencial.py](cinematica_diferencial.py) | Cinematica direta/inversa e odometria 2D | Conversao `(v, omega) <-> (w_esq, w_dir)` e pose `(x, y, theta)` |

## Execucao

```bash
python3 planejador_astar_grid.py
python3 filtro_kalman_1d.py
python3 cinematica_diferencial.py
```
