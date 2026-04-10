import pandas as pd 

try:
    archivo = input("- Ingresa el nombre de tu archivo.csv: ")
    df = pd.read_csv(archivo)

    print("-- Columnas:")
    print(df.columns)

    columna = input('-- Ingresa el nombre de la columna: ')
    
    promedio = df[columna].mean()
    print(f"El promedio de la {columna} es: {promedio}\n ")
    
    maximo = df[columna].max()
    print(f"El máximo de la {columna} es: {maximo}")

    minimo = df[columna].min()
    print(f"El mínimo de la {columna} es: {minimo}")

except: 
    print("ERROR!!!: Revisa el archivo o la columna") 