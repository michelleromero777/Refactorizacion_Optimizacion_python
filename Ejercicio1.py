numeros = [1,2,3,4,5]

total=0
for i in range(len(numeros)):
    total=total+numeros[i]
    
print(total)

""" 
1. ¿Qué hace el código? 
Con el uso del for se recorre cada elemento que hay en la lista de numeros
y va sumando cada uno de ellos y lo guarda en la variable de total, por ultimo
se manda a imprimir la suma total 

2. ¿Qué problemas de estilo tiene? 
El uso inecesario del len 

3. ¿Como podria mejorarse? 
En la parte de la suma bastaria con colocar un "total += numero" e igual
iria sumando cada numero que vaya encontrando
"""