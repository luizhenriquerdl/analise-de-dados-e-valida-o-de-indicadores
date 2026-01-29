import pandas as pd

# 1. Carregar dados
df = pd.read_csv("dados.csv")

# 2. Calcular indicadores
faturamento_total = df["valor_total"].sum()
total_compras = df["compras"].sum()
total_visitas = df["visitas"].sum()
ticket_medio = faturamento_total / total_compras if total_compras > 0 else 0
taxa_conversao = total_compras / total_visitas if total_visitas > 0 else 0

# 3. Definir metas
meta_faturamento = 1000
meta_ticket_medio = 250
meta_taxa_conversao = 0.2

# 4. Validar indicadores
validacoes = {
    "Faturamento Total": faturamento_total >= meta_faturamento,
    "Ticket Médio": ticket_medio >= meta_ticket_medio,
    "Taxa de Conversão": taxa_conversao >= meta_taxa_conversao
}

# 5. Exibir resultados
print("=== Indicadores ===")
print(f"Faturamento Total: R$ {faturamento_total}")
print(f"Ticket Médio: R$ {ticket_medio:.2f}")
print(f"Taxa de Conversão: {taxa_conversao:.2%}")

print("\n=== Validação ===")
for indicador, status in validacoes.items():
    print(f"{indicador}: {'OK' if status else 'Abaixo da meta'}")
