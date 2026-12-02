# Exercício 3

import pandas as pd
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# 1) Dados do exercício
# ------------------------------------------------------------
dados = {
    "dia": ["D1", "D2", "D3", "D4", "D5",
            "D6", "D7", "D8", "D9", "D10"],
    "preco": [25.50, 26.20, 25.80, 27.00, 28.50,
              27.80, 29.20, 30.50, 29.80, 31.00],
}

# ------------------------------------------------------------
# 2) DataFrame
# ------------------------------------------------------------
df = pd.DataFrame(dados)
df["variacao"] = df["preco"].diff()  # diferença em relação ao dia anterior
print("DataFrame:")
print(df)
print()

# ------------------------------------------------------------
# 3) Gráfico de linhas (verde = valorização, vermelho = desvalorização)
# ------------------------------------------------------------
plt.figure(figsize=(10, 5))
plt.plot(df["dia"], df["preco"], color="lightgray", linewidth=1, zorder=1)

for i in range(1, len(df)):
    cor = "green" if df.loc[i, "variacao"] > 0 else "red"
    plt.plot(df["dia"][i - 1:i + 1], df["preco"][i - 1:i + 1],
             color=cor, linewidth=2.5, zorder=2)

plt.scatter(df["dia"], df["preco"], color="black", zorder=3)
plt.title("Evolução do preço de fechamento das ações (10 dias)")
plt.xlabel("Dia")
plt.ylabel("Preço de fechamento (R$)")
plt.grid(True, linestyle="--", alpha=0.6)

# Legenda manual
plt.plot([], [], color="green", linewidth=2.5, label="Valorização")
plt.plot([], [], color="red", linewidth=2.5, label="Desvalorização")
plt.legend()

plt.tight_layout()
plt.savefig("grafico_acoes.png", dpi=150)
plt.show()

# ------------------------------------------------------------
# 4) Perguntas
# ------------------------------------------------------------

# a) Maior preço
maior = df["preco"].max()
dia_maior = df.loc[df["preco"] == maior, "dia"].iloc[0]
print(f"a) Maior preço: R$ {maior:.2f} ({dia_maior})")

# b) Menor preço
menor = df["preco"].min()
dia_menor = df.loc[df["preco"] == menor, "dia"].iloc[0]
print(f"b) Menor preço: R$ {menor:.2f} ({dia_menor})")

# c) Dias com queda no preço
quedas = df[df["variacao"] < 0]
print("c) Dias com queda:")
for _, linha in quedas.iterrows():
    print(f"   {linha['dia']}: R$ {linha['preco'] - linha['variacao']:.2f} "
          f"-> R$ {linha['preco']:.2f} ({linha['variacao']:+.2f})")

# d) Média dos preços de fechamento
media = df["preco"].mean()
print(f"d) Média dos preços: R$ {media:.2f}")

# e) Lucro: 100 ações compradas no primeiro dia e vendidas no último
qtd = 100
preco_compra = df["preco"].iloc[0]
preco_venda = df["preco"].iloc[-1]
lucro = (preco_venda - preco_compra) * qtd
print(f"e) Compra: R$ {preco_compra * qtd:.2f} | Venda: R$ {preco_venda * qtd:.2f} "
      f"| Lucro: R$ {lucro:.2f}")