# Importamos las librerias a utilizar:

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy.stats import chi2_contingency


##Creamos algunas funciones de gráficos para usarlas posteriormente:

### Función que genera boxplots:
def box_plot(df, columnas:list):
    if isinstance(columnas, str): 
        columnas = [columnas] #identifica si la variable "columna" es un texto y lo vuelve una lista

    fig, axes = plt.subplots(
        nrows=len(columnas),
        ncols=1,
        figsize=(9, 2 * len(columnas)),
        squeeze=False
    )

    for ax, columna in zip(axes[:, 0], columnas):
        sns.boxplot(x=df[columna].dropna(), ax=ax)
        ax.set_title(f"Boxplot de {columna}")
        ax.set_xlabel(columna)

    plt.tight_layout()
    plt.show()
    
### Función para generar graficos de barras para valores nulos
def g_barras (df, columnas:list):
    
    if isinstance(columnas, str): 
            columnas = [columnas] #identifica si la variable "columna" es un texto y lo vuelve una lista
    
    nulos = df[columnas].isna().sum()
    nulos = nulos[nulos > 0].sort_values()

    if nulos.empty:
        print("No hay valores nulos en las columnas seleccionadas.")
        return
    
    ax = nulos.plot(kind="barh", figsize=(8, 3), color="steelblue")
    ax.bar_label(
            ax.containers[0],
            labels=[f"{int(valor):,}" for valor in nulos],
            padding=4
    )

    ax.set_title(f"Cantidad de valores nulos segun por columna")
    ax.set_xlabel("Cantidad de valores nulos")
    ax.set_ylabel("Columna")
    ax.margins(x=0.1)  # deja espacio para las etiquetas

    plt.tight_layout()
    plt.show()
    
    
## Establecemos una consdicional para imputar segun la simetría entre la media y la mediana:

def imputacion (df,columna,grupos,umbral_skew=1):
    grupo = df.groupby(grupos)[columna]

    sesgo = grupo.transform("skew") #simetria entre media y mediana, mientras mas cercana a 0 mas simetria hay
    media = grupo.transform("mean") #imputa segun la media
    mediana = grupo.transform("median") #imputa segun la mediana

    valor = media.where(sesgo.abs() <= umbral_skew, mediana).round() 
        #si la simetría (skew) es menos de 1 usa media
        #si es mayor a 1 usa la mediana

    df[columna] = df[columna].fillna(valor)
    
    return df


def top3_por_preferencia(df_restaurantes, categorias_restaurantes, preferencia):
    mapa = {
        nombre.strip().casefold(): subcategorias
        for nombre, subcategorias in categorias_restaurantes.items()
    }

    clave = preferencia.strip().casefold()
    if clave not in mapa:
        opciones = ", ".join(categorias_restaurantes.keys())
        raise ValueError(f"Preferencia no reconocida. Opciones: {opciones}")

    aliases = {
        categoria.strip().casefold()
        for categoria in mapa[clave]
    }
    alias = (
        df_restaurantes["alias"]
        .astype("string")
        .str.strip()
        .str.casefold()
    )

    return (
        df_restaurantes.loc[alias.isin(aliases)]
        .sort_values(
            ["rating_bayesiano", "review_count"],
            ascending=[False, False]
        )
        .drop_duplicates(subset="id")
        .head(3)[
            ["name", "alias", "rating", "review_count", "rating_bayesiano", "url"]
        ]
        .reset_index(drop=True)
    )