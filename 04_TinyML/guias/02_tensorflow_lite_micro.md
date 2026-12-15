# Guia Pratico: TensorFlow Lite Micro (TFLM)

Referencia para converter modelos treinados em TensorFlow/Keras para formato flatbuffer `.tflite` quantizado e executa-los em microcontroladores sem sistema operacional.

## 1. Conversao e Quantizacao Full-Integer (INT8)

```python
import numpy as np
import tensorflow as tf

def representative_dataset():
    for amostra in x_treino[:200]:
        yield [amostra.astype(np.float32).reshape(1, -1)]

converter = tf.lite.TFLiteConverter.from_keras_model(modelo)
converter.optimizations = [tf.lite.Optimize.DEFAULT]
converter.representative_dataset = representative_dataset
converter.target_spec.supported_ops = [tf.lite.OpsSet.TFLITE_BUILTINS_INT8]
converter.inference_input_type = tf.int8
converter.inference_output_type = tf.int8

tflite_model = converter.convert()
with open("modelo_int8.tflite", "wb") as f:
    f.write(tflite_model)
```

## 2. Conversao para Cabecalho C (`.h`)

Microcontroladores sem sistema de arquivos leem o modelo diretamente da memoria Flash (`const unsigned char`):

```bash
xxd -i modelo_int8.tflite > modelo_dados.h
```

Adicione `alignas(16)` na declaracao do array em `modelo_dados.h` para garantir alinhamento otimo de memoria em arquiteturas ARM Cortex-M e Xtensa/RISC-V (ESP32):

```cpp
alignas(16) const unsigned char modelo_int8_tflite[] = { ... };
```

## 3. Dimensionamento do Tensor Arena

O TFLM nao utiliza `malloc` dinamico durante a inferencia. Toda a memoria de trabalho (tensores de entrada, saida e ativacoes intermediarias) deve ser pre-alocada em um buffer estatico:

```cpp
constexpr int kTensorArenaSize = 8 * 1024;
alignas(16) uint8_t tensor_arena[kTensorArenaSize];
```

Passos essenciais no `setup()` do firmware TFLM:
1. Carregar o flatbuffer com `tflite::GetModel(modelo_int8_tflite)`.
2. Registrar apenas os operadores usados no modelo (`MicroMutableOpResolver<N>`), evitando `AllOpsResolver` para economizar memoria Flash.
3. Instanciar `tflite::MicroInterpreter` e chamar `interpreter->AllocateTensors()`.
4. Verificar `interpreter->arena_used_bytes()` para ajustar `kTensorArenaSize` sem desperdicio de SRAM.

## 4. Alternativa Direta sem Runtime Externo

Para redes pequenas (como MLPs tabulares ou classificadores de poucas features de IMU), gerar os pesos diretamente em C/C++ reduz a pegada de Flash para poucos kilobytes. O exemplo em [../exemplos_esp32/classificador_gestos_esp32/README.md](../exemplos_esp32/classificador_gestos_esp32/README.md) implementa essa abordagem de forma autocontida.
