def pesquisa_binaria(lista, alvo):
    baixo = 0
    alto = len(lista) - 1  # Ajustado para o último índice válido

    while baixo <= alto:
        meio = (baixo + alto) // 2
        chute = lista[meio]

        if chute == alvo:  # Compara com o alvo desejado
            return meio
        elif chute < alvo:  # O alvo está na metade superior
            baixo = meio + 1
        else:  # O alvo está na metade inferior (chute > alvo)
            alto = meio - 1

    return None  # Retorna None se o nome não for encontrado

# Importante: a lista precisa estar em ordem alfabética!
nomes = ["Ana", "Bruno", "Carlos", "Daniela", "Eduardo,"]
resultado = pesquisa_binaria(nomes, "")

print(f"Índice encontrado: {resultado}") # Saída: 3


