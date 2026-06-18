def ler_numeros():
    numeros = input().split()
    return [int(numero) for numero in numeros]