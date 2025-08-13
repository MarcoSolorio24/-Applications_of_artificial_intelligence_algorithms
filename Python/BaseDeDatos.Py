import pandas as pd
# Cargar la base de datos desde un archivo CSV
df = pd.read_csv("Catalog_v2.csv")

# Mostrar las primeras filas para verificar
print("Vista previa de la base de datos:")
print(df.head(), "\n")

# Determinar atributos (columnas)
atributos = list(df.columns)
print(f"Atributos encontrados ({len(atributos)}):")
print(atributos, "\n")

# Determinar número de instancias (filas)
num_instancias = df.shape[0]
print(f"Número de instancias (filas): {num_instancias}")

# Información general de la base de datos
print("\nInformación general:")
print(df.info())
