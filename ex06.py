texto = input()

quantidade = sum(1 for letra in texto.lower() if letra in "aeiou")

print(quantidade)