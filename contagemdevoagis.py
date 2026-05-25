palavra = input("Digite uma palavra: ")
vogais = "aeiouáéíóúâêîôûãõ"
contador_vogais = 0

for letra in palavra.lower():
    if letra in vogais:
        contador_vogais += 1

print(f"A palavra '{palavra}' contém {contador_vogais} vogais.")