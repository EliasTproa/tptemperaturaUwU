def menor_numero(listas):
    menor = listas[0]
    for elemento in listas:
        if elemento<menor:
            menor=elemento
    return menor