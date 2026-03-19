numeros = [5,10,15,20,25]

""" Crear funciones para: 
- calcular promedio 
- encontrar maximo 
- encontrar minimo 

Requisitos: 
- codigo limpio 
- funciones reutilizables 
- evitar duplicado """

def promedio(lista):
    total = 0
    for num in lista:
        total += num
    return total / len(lista)

def maximo(lista):
    mayor = lista[0]
    for num in lista:
        if num > mayor:
            mayor = num
    return mayor

def minimo(lista):
    menor = lista[0]
    for num in lista:
        if num < menor:
            menor = num
    return menor


print(promedio(numeros))  
print(maximo(numeros))    
print(minimo(numeros))    