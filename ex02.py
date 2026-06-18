def descendentes(arvore):
    return [filho[0] for filho in arvore[1:]] + \
           [d for filho in arvore[1:] for d in descendentes(filho)]

arvore = [
    "João",
    ["Maria",
        ["Pedro"],
        ["Ana"]
    ],
    ["Carlos",
        ["Lucas"]
    ]
]

print(descendentes(arvore))