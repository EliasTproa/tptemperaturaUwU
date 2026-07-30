def calcular_temperatura(lista):
    total=0
    contador=0
    contador2=0
    for elemnto in lista:
        contador+=1
        total+=elemnto
    if elemnto>20:
      contador2+=1
    promedio=total/contador
    return promedio
