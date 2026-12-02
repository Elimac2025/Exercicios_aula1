# Exercício 2

import pandas as pd
import matplotlib.pyplot as plt

dados = {
    "cliente": ["C1", "C2", "C3", "C4", "C5",
                "C6", "C7", "C8", "C9", "C10"],
    "setor": ["Tecnologia", "Indústria", "Comércio",
              "Tecnologia", "Indústria", "Comércio",
              "Tecnologia", "Indústria", "Comércio",
              "Tecnologia"],
    "vendas": [1500, 2500, 1200, 3000, 4500,
               2000, 3500, 5000, 2800, 4000],
}

df = pd.DataFrame(dados)
print(df)
print()

faturamento_setor = df.groupby("setor")["vendas"].sum().sort_values(ascending=False)
print("Faturamento total por setor:")
print(faturamento_setor)
print()

plt.figure(figsize=(8, 5))
barras = plt.bar(faturamento_setor.index, faturamento_setor.values,
                 color=["tab:blue", "tab:orange", "tab:green"])
plt.bar_label(barras, fmt="R$ %.0f", padding=3)
plt.title("Faturamento total por setor")
plt.xlabel("Setor")
plt.ylabel("Faturamento (R$)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()
plt.savefig("grafico_faturamento_setor.png", dpi=150)
plt.show()

# a) Maior faturamento (trata empate)
maior = faturamento_setor.max()
setores_maior = faturamento_setor[faturamento_setor == maior].index.tolist()
print(f"a) Maior faturamento: {', '.join(setores_maior)} (R$ {maior:,.2f})")

# b) Menor faturamento
menor = faturamento_setor.min()
setores_menor = faturamento_setor[faturamento_setor == menor].index.tolist()
print(f"b) Menor faturamento: {', '.join(setores_menor)} (R$ {menor:,.2f})")

# c) Cliente com a maior compra
linha = df.loc[df["vendas"].idxmax()]
print(f"c) Maior compra: {linha['cliente']} ({linha['setor']}) - R$ {linha['vendas']:,.2f}")

# d) Faturamento total
print(f"d) Faturamento total: R$ {df['vendas'].sum():,.2f}")

# e) Média por setor
print("e) Média de vendas por setor:")
print(df.groupby("setor")["vendas"].mean())