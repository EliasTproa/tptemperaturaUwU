def mayor_numero(listas):
    mayor = listas[0]
    for elemento in listas:
        if elemento>mayor:
            mayor=elemento
    return mayor