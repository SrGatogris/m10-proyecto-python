import os
import pandas as pd
from thefuzz import fuzz, process

# Definir el directorio de trabajo (lugar en el cual se encuentran los archivos)

directorio = r"C:\Users\javie\OneDrive\Documentos\IT-PRG\Curso de Python\Analisis Datos Capacitacion\M10\proyecto"

os.chdir(directorio)

# print("Directorio de trabajo", os.getcwd())

df_ventas = pd.read_csv("Ventas.csv")
df_vendedores = pd.read_csv("Vendedores.csv")

# print(df_ventas.info())

# print(df_vendedores.info())

# Limpiar nombres de empresas

df_ventas["empresa"] = df_ventas["empresa"].str.lower().str.strip()

df_vendedores["empresa"] = df_vendedores["empresa"].str.lower().str.strip()

def encontrar_mejor_match(nombre, lista_empresas):
    mejor_match, score = process.extractOne(nombre, lista_empresas, scorer=fuzz.token_sort_ratio)
    # print(score)
    return mejor_match if score > 33 else None

df_ventas["empresa_corregida"] = df_ventas["empresa"].apply(lambda x: encontrar_mejor_match(x, df_vendedores["empresa"].tolist()))
# print(df_ventas.tail(10))

df_final = df_ventas.merge(df_vendedores, left_on="empresa_corregida", right_on="empresa", how="left")
print(df_final.head())

# Corregir nombre de las columnas

df_final.rename(columns={"empresa_x": "empresa_original"}, inplace=True)

df_sin_match = df_final[df_final["empresa_corregida"].isna()]

print(df_sin_match)

df_final.to_csv("resultados_cruce.csv", index=False)
df_sin_match.to_csv("registro_sin_cruce.csv", index=False)

