def buscaMenor(arr):
    menor = arr[0]
    menor_indice = 0
    for i in range(1, len(arr)):
        if arr[i] < menor:
            menor = arr[i]
            menor_indice = i
            return menor_indice

def ordenacaoporSelecao(arr):
    novoArr = []
    copiaArr = list(arr)  # copia o array antes de modificá-lo
    for i in range(len(copiaArr)):
        menor = buscaMenor(copiaArr)
        novoArr.append(copiaArr.pop(menor))
        return novoArr

print(ordenacaoporSelecao([5, 3, 6, 2, 10]))