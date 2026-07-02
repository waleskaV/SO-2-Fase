# Simulador de Memoria Cache

Este projeto implementa um simulador de memoria cache em Python.

Foram implementadas as politicas:

- FIFO
- LRU
- LFU

## Como executar

cd projeto_cache

python cache_simulator.py --input data/traceatualizado.csv --policy fifo --capacity 100

python cache_simulator.py --input data/traceatualizado.csv --policy lru --capacity 500

python cache_simulator.py --input data/traceatualizado.csv --policy lfu --capacity 1000


## Flags obrigatorias

- `--input`: arquivo CSV contendo os acessos.
- `--policy`: politica de substituicao. Pode ser `fifo`, `lru` ou `lfu`.
- `--capacity`: capacidade maxima do cache.


## Gerar graficos

Para gerar os gráficos do projeto, é necessário instalar a biblioteca **Matplotlib**.

pip install matplotlib

python graficos.py

Os graficos serao salvos na pasta `resultados`.
