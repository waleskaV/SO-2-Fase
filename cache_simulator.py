import argparse
import csv


def ler_trace(nome_arquivo):
    acessos = []
    with open(nome_arquivo, newline='', encoding='utf-8') as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            acessos.append(linha['item_id'])
    return acessos


def simular_fifo(acessos, capacidade):
    cache = []
    hits = 0
    misses = 0

    for item in acessos:
        if item in cache:
            hits += 1
        else:
            misses += 1
            if len(cache) >= capacidade:
                cache.pop(0)
            cache.append(item)

    return hits, misses


def simular_lru(acessos, capacidade):
    cache = []
    hits = 0
    misses = 0

    for item in acessos:
        if item in cache:
            hits += 1
            cache.remove(item)
            cache.append(item)
        else:
            misses += 1
            if len(cache) >= capacidade:
                cache.pop(0)
            cache.append(item)

    return hits, misses


def simular_lfu(acessos, capacidade):
    cache = []
    frequencias = {}
    hits = 0
    misses = 0

    for item in acessos:
        if item in cache:
            hits += 1
            frequencias[item] += 1
        else:
            misses += 1
            if len(cache) >= capacidade:
                menor_frequencia = min(frequencias[item_cache] for item_cache in cache)
                for item_cache in cache:
                    if frequencias[item_cache] == menor_frequencia:
                        cache.remove(item_cache)
                        del frequencias[item_cache]
                        break
            cache.append(item)
            frequencias[item] = 1

    return hits, misses


def executar_simulacao(acessos, politica, capacidade):
    if politica == 'fifo':
        return simular_fifo(acessos, capacidade)
    elif politica == 'lru':
        return simular_lru(acessos, capacidade)
    elif politica == 'lfu':
        return simular_lfu(acessos, capacidade)
    else:
        raise ValueError('Politica invalida. Use fifo, lru ou lfu.')


def main():
    parser = argparse.ArgumentParser(description='Simulador simples de memoria cache')
    parser.add_argument('--input', required=True, help='Arquivo CSV com a coluna item_id')
    parser.add_argument('--policy', required=True, choices=['fifo', 'lru', 'lfu'], help='Politica de substituicao')
    parser.add_argument('--capacity', required=True, type=int, help='Capacidade do cache')

    args = parser.parse_args()

    if args.capacity <= 0:
        print('A capacidade deve ser maior que zero.')
        return

    acessos = ler_trace(args.input)
    hits, misses = executar_simulacao(acessos, args.policy, args.capacity)
    total = len(acessos)
    hit_ratio = (hits / total) * 100 if total > 0 else 0

    print('Resultado da simulacao')
    print('Politica:', args.policy.upper())
    print('Capacidade:', args.capacity)
    print('Total de acessos:', total)
    print('Hits:', hits)
    print('Misses:', misses)
    print('Hit Ratio: {:.2f}%'.format(hit_ratio))


if __name__ == '__main__':
    main()
