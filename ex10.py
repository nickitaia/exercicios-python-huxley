numeros = list(map(int, input().split()))

positivos = [numero for numero in numeros if numero > 0]

print(positivos)