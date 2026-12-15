# Controle PID para Robotica

Implementacao pratica de um controlador Proporcional-Integral-Derivativo (PID) em tempo discreto para seguimento de linha em Arduino e simulacao numerica em Python para estudo de sintonia.

## Equacao em Tempo Discreto

Dado um erro `e(k) = setpoint - medicao(k)` em um periodo de amostragem constante `dt`:

```text
u(k) = Kp * e(k) + Ki * integral(k) + Kd * (e(k) - e(k-1)) / dt
```

- **Termo Proporcional (`Kp`)**: reage proporcionalmente ao erro instantaneo. Valores muito altos causam oscilacao continua.
- **Termo Integral (`Ki`)**: elimina erro em regime permanente acumulado ao longo do tempo. Requer limitacao (**anti-windup**) para evitar saturacao.
- **Termo Derivativo (`Kd`)**: antecipa a taxa de variacao do erro, amortecendo sobressinal (overshoot) em curvas bruscas.

## Guia Rapido de Sintonia (Ziegler-Nichols Simplificado)

1. Zere `Ki = 0` e `Kd = 0`.
2. Aumente `Kp` gradualmente ate o robo acompanhar a pista com pequenas oscilacoes constantes.
3. Aumente `Kd` ate amortecer as oscilacoes sem introduzir trepidacao por ruido de sensor.
4. Adicione um valor pequeno de `Ki` apenas se houver desvio persistente (por exemplo, motores desbalanceados).

## Arquivos

- [pid_seguidor_linha.ino](pid_seguidor_linha/pid_seguidor_linha.ino): firmware Arduino Uno com barra de 5 sensores IR (`A0..A4`), calculo de posicao ponderada e saturacao de integral.
- [simulador_pid.py](simulador_pid.py): simulacao em Python de um sistema massa-mola-amortecedor controlado por PID, exibindo overshoot, tempo de acomodacao e erro estacionario.

### Execucao do Simulador

```bash
python3 simulador_pid.py --kp 28.0 --ki 6.0 --kd 8.5
```
