import pandas as pd
# Dirección del archivo descargado (spotify.csv)
file_path = "C:/Users/villa/OneDrive/Escritorio/ITESM Y TODO LO DEMÁS/ITESM/CIENCIA DE DATOS Y MATEMÁTICAS/SEMESTRE 1/Herramientas de la computación el arte de la analítica/retoAnalitica/spotify.csv"

def load_data(file_path):
    "Carga el archivo CSV y devuelve el DataFrame."
    df = pd.read_csv(file_path)
    return df

def data_info(df):
    "Devuelve dimensiones, tipos de datos y valores nulos"
    info = {"filas_columnas": df.shape, "tipos_datos": df.dtypes, "valores_nulos": df.isnull().sum()}
    return info

def variables(df):
    "Estadísticas y ejemplos de valores únicos."
    descriptivas = df.describe(include='all')
    unicos = {}
    for col in df.select_dtypes(include='object').columns:
        unicos[col] = df[col].unique()[:10]  # Devuelve las primeras 10 columnas
    return descriptivas, unicos

def medidas_ten_cen_y_dis(df):
    "Media, mediana y desviación estándar."
    stats = {}
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    for col in numeric_cols:
        stats[col] = {"media": df[col].mean(), "mediana": df[col].median(), "desviacion_estandar": df[col].std()}
    return stats

def range(df):
    "Calcula el rango de las variables numéricas."
    ranges = {}
    numeric_cols = df.select_dtypes(include=['int64', 'float64']).columns
    for col in numeric_cols:
        ranges[col] = df[col].max() - df[col].min()
    return ranges

def main():
    df = load_data(file_path)
    df.columns = df.columns.str.strip()  # limpiar espacios
    print(df.columns)  # verificar nombres de columnas

    info = data_info(df)
    print("\nDimensiones:", info["filas_columnas"])
    print("\nTipos de datos:\n", info["tipos_datos"])
    print("\nValores nulos:\n", info["valores_nulos"])

    stats = medidas_ten_cen_y_dis(df)
    print("\nMedidas de tendencia central y dispersión:")
    print(pd.DataFrame(stats).T)

    rango = range(df)
    print("\nRango (máximo - mínimo) de las columnas numéricas:")
    print(pd.Series(rango))
main() 