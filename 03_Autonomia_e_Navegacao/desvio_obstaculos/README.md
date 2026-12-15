# Desvio de Obstaculos com Campo Potencial Artificial (APF)

Planejador local 2D baseado no metodo de Campos Potenciais Artificiais, no qual o objetivo exerce uma forca atrativa sobre o robo e cada obstaculo dentro de um raio de influencia exerce uma forca repulsiva.

## Formulacao Matematica

- **Forca atrativa**: `F_att = k_att * (p_objetivo - p_robo)`
- **Forca repulsiva** (para obstaculos com distancia `d < raio_influencia`):

```text
F_rep = k_rep * (1/d - 1/raio_influencia) * (1 / d^2) * vetor_unitario_afastamento
```

- **Forca resultante**: `F_total = F_att + soma(F_rep)`

## Limitacoes Conhecidas

O metodo APF e rapido e reativo, mas pode sofrer com **minimos locais** quando a soma das forcas atrativa e repulsiva se anula em configuracoes simetricas (ex.: corredor em formato de U). Em aplicacoes reais, combina-se o APF com um planejador global (como A*, Dijkstra ou Nav2).

## Execucao

```bash
python3 campo_potencial_artificial.py
```
