import pandas as pd
import numpy as np
from faker import Faker
import random

fake = Faker("pt_BR")

n = 200000

dados = []

for i in range(n):

    idade = random.randint(18, 65)
    salario = round(random.normalvariate(5000, 1500), 2)

    dados.append({
        "id_cliente": i,
        "nome": fake.name(),
        "cidade": fake.city(),
        "idade": idade,
        "salario": salario,
        "data_cadastro": fake.date_between(start_date="-5y", end_date="today")
    })

df = pd.DataFrame(dados)

# -----------------------------
# Inserindo valores duplicados
# -----------------------------

duplicados = df.sample(200)
df = pd.concat([df, duplicados], ignore_index=True)

# -----------------------------
# Inserindo valores nulos
# -----------------------------

for col in ["idade", "salario"]:
    idx = np.random.choice(df.index, 500, replace=False)
    df.loc[idx, col] = np.nan

# -----------------------------
# Inserindo valores fora do padrão
# -----------------------------

idx = np.random.choice(df.index, 100, replace=False)
df.loc[idx, "idade"] = -5

idx = np.random.choice(df.index, 100, replace=False)
df.loc[idx, "salario"] = -1000

# -----------------------------
# Inserindo outliers
# -----------------------------

idx = np.random.choice(df.index, 50, replace=False)
df.loc[idx, "salario"] = df["salario"].mean() * 20

# -----------------------------
# Salvando dataset
# -----------------------------

df.to_excel("dataset_erros_200k.xlsx", index=False)

print("Dataset criado com sucesso!")