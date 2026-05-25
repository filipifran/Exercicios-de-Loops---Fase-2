numeros = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

soma_total = 0

print("=== Números na lista ===")

for linha in numeros:
    for numero in list(linha):
        print(numero)
        soma_total += numero  

print("=" * 24)
print(f"Soma total de todos os números: {soma_total}")