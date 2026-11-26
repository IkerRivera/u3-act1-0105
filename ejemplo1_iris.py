import os
import pandas as pd
## Iker Montoya 0105
# URL del dataset público
url = "https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv"
# Descargar y cargar el CSV
datos = pd.read_csv(url)
print(datos)
# Guardar una copia local en la carpeta dataset
datos.to_csv("datasets/iris.csv", index=False)
# Explorar los datos
print("PRIMERAS 5 FILAS")
print(datos.head())
print()
print("\nCANTIDAD DE FILAS Y COLUMNAS")
print(datos.shape)
print("\\nINFORMACION DEL DATASET")
print(datos.info())
print("\\nCARACTERISTICAS (X) columnas especies ")
X = datos.drop(columns=["species"])
print(X.head())
print("\\nVARIABLE OBJETIVO (y)")
y = datos["species"]
print(y.head())
print("\\nESPECIES REGISTRADAS")
print(y.unique())
