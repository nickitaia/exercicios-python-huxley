matriz = eval(input())

pares = [numero for linha in matriz for numero in linha if numero % 2 == 0]

print(pares)