from funciones.promedio import*
from funciones.mayor import*
from funciones.menor import*
from funciones.menur import*
from funciones.mostar import*
from funciones.contar import*
from funciones.ordenar import*
lista=[]

while True:
    rt=menu_mn()
    
    if rt==1:
        x=int(input("ingrese ua temperatura "))
        lista.append(x)
    if rt==2:
        promedio= calcular_temperatura(lista)
        print(promedio)
    if rt==3:
        ma=mayor_numero(lista)
        print(ma)
    if rt==4:
        me=menor_numero(lista)
        print(me)
    if rt==5:
        most=mostar(lista)
        print(most)
    if rt==6:
        ca=contar_tem(lista)
        print(ca)
    if rt==7:
        o=orden(lista)
        print(o)
    if rt==8:
        break
