quantidade_pessoas = int(input("Quantas pessoas ficarão no quarto (1 a 4)? "))

quarto = []

for i in range(quantidade_pessoas):
    print(f"\n--- Cadastro do {i+1}º hóspede ---")
    nome = input("Digite o nome: ")
    cpf = input("Digite o CPF: ")
    
    quarto.append([nome, f"cpf:{cpf}"])

print("\n=== Registro do Quarto Concluído ===")
print(quarto)