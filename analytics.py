import os

import pandas as pd

# 1. Variables y estructuras de datos
RUTA_CSV = "data/ventas.csv"
RUTA_JSON = "data/clientes.json"
REGION_FILTRO = "Norte"

CATEGORIAS_VALIDAS = ["Tecnología", "Periféricos", "Software"]

TASAS_CAMBIO = {"USD": 1.0, "EUR": 0.85, "CLP": 900}


# 2. Lectura de datos con manejo de errores
def cargar_datos(ruta_csv: str, ruta_json: str) -> tuple:
    try:
        ventas = pd.read_csv(ruta_csv, parse_dates=["fecha"])
        clientes = pd.read_json(ruta_json)
        return ventas, clientes
    except FileNotFoundError as e:
        print(f"Error: {e}. Verifica las rutas de los archivos.")
        return None, None
    except Exception as e:
        print(f"Error inesperado: {e}")
        return None, None


# 3. Transformación
def transformar_datos(df: pd.DataFrame) -> pd.DataFrame:
    # WHERE: filtrar por región y categorías válidas
    mask = (df["region"] == REGION_FILTRO) & (df["categoria"].isin(CATEGORIAS_VALIDAS))
    df_filtrado = df.loc[mask].copy()

    # SELECT: crear nueva columna
    df_filtrado["venta_total"] = df_filtrado["cantidad"] * df_filtrado["precio"]

    # GROUP BY: ventas por región y categoría
    df_agregado = df_filtrado.groupby(["region", "categoria"]).agg(
        total_ventas=("venta_total", "sum"),
        promedio_precio=("precio", "mean"),
    ).reset_index()
    return df_agregado

