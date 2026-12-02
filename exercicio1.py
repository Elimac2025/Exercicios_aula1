import pandas as pd 
import matplotlib.pyplot as plt

dados = {
    "tempo": ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00"],
    "temperatura": [25, 28, 32, 35, 38, 42, 45]
}

df = pd.DataFrame (dados)
print("=== DataFrame ===")
print(df)

plt.figure(figsize=(10, 5))
plt.plot(df["tempo"], df["temperatura"], marker="o", color="red")
plt.title("Variação da temperatura da máquina ao longo do dia")
plt.xlabel("Horário")
plt.ylabel("Temperatura (ºC)")
plt.grid(True)
plt.tight_layout()
plt.show()

idx_max = df["temperatura"].idxmax()
print("\na) Maior temperatura:", df["temperatura"].max(), "ºC")
print("   Registrada às:", df.loc[idx_max, "tempo"])

print("\nb) Menor temperatura:", df["temperatura"].min(), "ºC")

df["variacao"] = df["temperatura"].diff()
maior = df["variacao"].max()

print("\nc) Maior elevacao:", maior, "ºC")
for i in df.index[df["variacao"] == maior]:
    print(f"  Entre {df.loc[i-1, 'tempo']} e {df.loc[i, 'tempo']}")

media = df["temperatura"].mean()

