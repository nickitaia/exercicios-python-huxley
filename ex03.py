def achatar(lista):
    resultado = []

    for elemento in lista:
        if isinstance(elemento, list):
            resultado.extend(achatar(elemento))
        else:
            resultado.append(elemento)

    return resultado


def achatar_comp(lista):
    return [
        x
        for elemento in lista
        for x in (achatar_comp(elemento) if isinstance(elemento, list) else [elemento])
    ]


# Teste
lista = [1, 2, [4, 2], 5, [2, [1, 2, 3], [[1]]], 8]

print("Sem compreensões:", achatar(lista))
print("Com compreensões:", achatar_comp(lista))