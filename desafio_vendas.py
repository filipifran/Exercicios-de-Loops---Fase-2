meta = 10000
vendas = [
    ['João', 15000],
    ['Julia', 27000],
    ['Marcus', 9900],
    ['Maria', 3750],
    ['Ana', 10300],
    ['Alon', 7870],
]

print("=== Vendedores que bateram a meta ===")

for item in vendas:
    vendedor = item[0]
    valor_venda = item[1]
    
    if valor_venda >= meta:
        print(f"Vendedor: {vendedor} | Vendeu: R${valor_venda:,.2f}")