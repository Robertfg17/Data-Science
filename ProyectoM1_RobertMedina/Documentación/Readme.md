# Proyecto Integrador – M1

## 1. Descripción del proyecto

Este proyecto desarrolla un programa en Python para apoyar a InsightReach, una empresa de marketing digital, en la optimización de su estrategia de segmentación de clientes. Mediante el análisis de datos, busca identificar segmentos relevantes y mejorar la efectividad de sus campañas personalizadas dirigidas a negocios locales.

## 2. Requerimientos y preparación del entorno para uso del código

Se requiere tener instaladas las siguientes librerías:

- **NumPy**: Operaciones numéricas y manejo de arreglos.
- **Pandas**: Manipulación y análisis de datos.
- **Matplotlib**: Creación de gráficos y visualizaciones.
- **Seaborn**: Visualización estadística de datos.
- **SciPy**: Aplicación de pruebas estadísticas, como chi-cuadrado.

Asimismo, se utilizarán las siguientes fuentes y módulos propios de Python y del código:

- **sys**: Acceso a funciones y parámetros del intérprete de Python.
- **importlib**: Importación y gestión dinámica de módulos.
- **funciones.py**: Módulo desarrollado para el proyecto que contiene funciones auxiliares utilizadas en la ejecución y el procesamiento de datos.

`funciones.py` contiene:

- `box_plot(df, columnas: list)`: Realiza un gráfico boxplot para las variables numéricas para identificación de outliers.
- `g_barras(df, columnas: list)`: Realiza un gráfico de barras vertical con la cantidad de valores nulos de cada columna.
- `imputación(df, columna, grupos, umbral_skew=1)`: Evalúa la simetría entre la media y la mediana de una variable y decide mediante cuál imputar los valores nulos/errores.
- `top3_por_preferencia(df_restaurantes, categorias_restaurantes, preferencia)`: Devuelve los 3 mejores restaurantes según la `preferencia_alimenticia` que se le pide; si hay empate, elige el de mayor número de reseñas.

Se debe contar con acceso a la **API de Yelp** y con el archivo CSV `base_restaurantes_USA_v2.csv`, el cual contiene la información de "clientes" [nombre, ciudad, etc.] actuales de restaurantes.

## 3. Descripción del código

### Avance_1_Eda

Contiene la parte central del código y es donde se concentra la mayor parte de la información.

1. Comienza con la instalación e importación de las librerías y módulos identificados previamente en los requisitos.
2. Importación y lectura del archivo CSV (`base_restaurantes_USA_v2.csv`), que se convierte en DataFrame con pandas (`df_archivo_base_restaurantes`).
3. **Exploración y diagnóstico general del DF**: Aplica `.shape` y `.info()` para mostrar la cantidad total de registros, columnas, la etiqueta de cada columna, el tipo de dato de cada columna y la cantidad de valores no nulos de cada una.
4. **Definición de variables**: Toma en cuenta el tipo de dato de cada columna y construye variables según dicho tipo: Numéricas [`int64` y `float64`], Categóricas [`str`: conjunto definido de categorías o valores] y de Texto abierto [`str`: contienen información textual libre, sin categorías predefinidas].
5. **Exploración y diagnóstico de variables numéricas**: Obtención del % de valores nulos de cada columna/variable numérica con `.isna().mean().mul(100)` y el total de valores nulos utilizando la función `g_barras`. Posteriormente usa la función `box_plot` para ver outliers y `.describe()` para parámetros estadísticos iniciales.

   Dentro de "numéricas" se evalúa `id_personas` por estar mal categorizada dentro de estas, aplicando `.count()` y `.nunique()` para ver registros repetidos.
6. **Exploración y diagnóstico de variables categóricas**: Se utiliza `g_barras` para ver valores nulos, y un bucle `for` para ver en cada variable si hay categorías repetidas, mal escritas u otro error.
7. **Exploración y diagnóstico de variables de texto abierto**: Aplica `.isna().mean().mul(100)` y posteriormente `g_barras` para ver el porcentaje de nulos y la cantidad total de nulos en cada variable.

   Adicionalmente se realiza una verificación para identificar si hay posibles clientes repetidos que no se detectan con `id_personas`. Para ello se normalizaron las variables: Nombre, Apellido, Correo y Teléfono. Esta verificación crea alertas agrupando combinaciones de dichas variables: `k1 = ["nombre", "apellido"]  # mismo nombre y apellido`, `k2 = [...]`. No toda combinación es por causa de duplicados; solo son alertas que deben evaluarse.
8. **Limpieza y normalización de datos**: Se crea una copia del DF (`df_base_restaurantes`) y se comienza con la limpieza de valores nulos y errores, y la imputación de los mismos con valores estadísticos elegidos.
9. **Limpieza y normalización de variables de texto abierto**: Debido a que se trata de variables únicas e independientes de cada "cliente", se imputan los `NaN` con "No disponible".
10. **Limpieza y normalización de las variables categóricas**: Únicamente se encontró data nula en `preferencias_alimenticias`. Para ver si se puede imputar en base a otras variables se utilizaron las técnicas estadísticas chi-cuadrado y V de Cramér, entre la variable de estudio y `estrato_socioeconomico` y ciudad. Al no encontrarse una relación "fuerte" (diferenciada por grupos), se imputó con "No disponible".
11. **Limpieza y normalización de variables numéricas**: `id_persona` se cambia a tipo [int → str] al ser un código de identidad. Para `edad` y `frecuencia_visita` se transforman los outliers a valores nulos. Posteriormente se evalúa la simetría entre la media y la mediana del grupo de variables `groupby(["ciudad_residencia", "estrato_socioeconomico"])["edad"]` con la función `imputación` y se imputan los valores nulos de `edad`. Luego se hace el mismo procedimiento para imputar los valores nulos de `frecuencia_visita`, pero esta vez añadiendo al grupo de variables la columna `genero`. Se procede a mostrar y validar los cambios con la función `box_plot` y `.isna().sum()`.
12. Se muestra con `.info()` la estructura final del DF limpiado y normalizado y se crea un CSV de dicho DF en la carpeta `Archivos` (`base_restaurantes_normalizada_v00.csv`).
13. **Análisis y segmentación para identificación de propuestas**: Se crea una copia del DF anterior (`df_base_clientes_normalizada`). Mediante un gráfico de barras vertical se obtiene el total de clientes por `ciudad_residencia` y el porcentaje de clientes que cada ciudad representa respecto al total.
14. Se generan 2 gráficos de barras verticales: uno con el gasto total promedio por ciudad (con `promedio_gasto_comida` como línea de tendencia en cada ciudad) y otro entre el total de `frecuencia_visitas` y la `ciudad_residencia` (con el promedio de `frecuencia_visitas` como línea de tendencia de cada ciudad).
15. Se realiza un gráfico de correlación de Spearman y un mapa de calor para representar la correlación entre las variables numéricas, identificar si hay una correlación grande o pequeña y establecer qué variables usar.
16. Se crea la columna/variable `gasto_estimado_total`, multiplicando las variables `promedio_gasto_comida` y `frecuencia_visita`.
17. Se muestra un gráfico de cuadrantes tomando X: total de clientes por ciudad; Y: media de `gasto_estimado_total` por cliente. Además, la burbuja de cada ciudad representa el `ingreso_mensual_promedio`.
18. Se realiza un gráfico de barras apiladas entre `membresia_premium` y `estrato_socioeconomico`, para mostrar el % de personas que sí la adquirieron.
19. Se realizan 2 mapas de calor: `preferencias_alimenticias` con `gasto_promedio_comida`, y `preferencias_alimenticias` con el promedio de `frecuencia_visitas`.
20. Se realizan 2 mapas de calor: `consumo_licor` con `gasto_estimado_promedio`, y `consumo_licor` con `preferencia_alimenticia`.
21. Se agrupa en 2 a quienes "Sí tienen al menos un medio de contacto" y a quienes "No tienen ningún medio de contacto"; se crea un gráfico de barras que muestra el % y la cantidad de personas de cada grupo. Se añade un gráfico de tendencias que muestra el `ingreso_promedio_mensual`.
22. Se genera un gráfico de barras entre los grupos previamente mencionados y se coloca el % y la cantidad de personas que tienen membresía premium en ambos grupos.
23. **Filtrado del DF por una ciudad escogida**: Se crea la variable `ciudad_objetivo` con el valor de la ciudad escogida (`"Miami"`). Se realiza el filtrado con dicha variable, se crea el DF `df_clientes_ciudad_objetivo` y se genera un CSV en la carpeta `Archivos` (`base_clientes_ciudad_objetivo.csv`).

### Avance_2_Api_Yelp

1. En este notebook se extrae la información de restaurantes mediante la API de Yelp. Se comienza instalando e importando los mismos requerimientos que en el avance `Eda_1`.
2. Se establece la ruta de la API, la API key, el client ID y los headers.
3. Se genera la variable ciudad para obtener solo los restaurantes de esa ciudad.
4. Se extrae un archivo `.json` inicial y se evalúan los parámetros y keys [`businesses`, `total`, `region`].
5. Se genera un DF (`df_yelp_miami`) en base a los `businesses` del `.json` mencionado.
6. Se genera un bucle `while` para obtener todos los registros de restaurantes posibles. Se toma en cuenta el total de restaurantes de la API para la "ciudad objetivo", el total de registros que puede extraer la API (240) y un contador para detener el bucle. Los registros se van añadiendo como DFs (1 DF cada 50 registros) en una `lista_consolidada`.
7. Se concatena la `lista_consolidada` para obtener un `df_concatenado`.
8. Se realiza la exploración del DF para medir la cantidad de restaurantes obtenidos: total de registros, nombre y cantidad de columnas/variables, y el tipo de dato de cada columna [`str`, `int64`, etc.].
9. **Validación, limpieza y normalización**: Se toman solo las columnas de interés en `columnas_yelp_final`. Se utiliza la función `box_plot` para ver outliers, `.describe()` para ver métricas estadísticas iniciales y la función `g_barras` para ver valores nulos.
10. Identificados los valores nulos, outliers y errores, se procede a imputar: `price` se imputa con "falta información" debido a que no es variable numérica. Asimismo, se cambian las categorías de `price` [`$`, `$$`, `$$$`, `$$$$`] → [bajo, medio, alto, muy alto].
11. Se encontró que existen restaurantes con bajo `review_count` y alto `rating`. Para evaluar la relación entre ambas se usó la correlación de Spearman y se ejecutó un gráfico de dispersión (Y: rating; X: log(1 + visitas)) con línea de tendencia.
12. En caso de salir una relación negativa (más visitas, menor rating), se realiza un **procedimiento bayesiano empírico** tomando la media de `rating` como referencia. A menos visitas, el rating se castiga más y se acerca más al promedio (tanto si es alto como muy bajo). Mientras más visitas, el rating se castiga mucho menos y varía muy poco. Se realiza nuevamente el gráfico de dispersión para evaluar los cambios. Dichos ratings "castigados" se guardan en una nueva columna del DF, `ratings_bayesianos`.
13. Se desempaquetan las `categories` de comida de cada restaurante, que estaban como diccionarios. Para ello se utiliza `pd.json_normalize` sobre `df_concatenado` y se crea un DF (`df_yelp_miami_final`).
14. Se verifica la estructura final del DF con `.info()`; debido al desempaquetamiento la cantidad de registros se incrementó, sin embargo el número de restaurantes se mantiene. Se genera un CSV en la carpeta `Archivos` (`Archivos/base_yelp_miami.csv`).

### Avance_1_Eda (integración)

1. Se importa y se lee el archivo `base_yelp_miami.csv` obtenido en el avance 2, se genera el DF `df_yelp_miami` y se revalida su estructura con `.info()`.
2. **Preparación para la integración**: Se usa la columna `alias` del CSV leído y la columna `preferencias_alimenticias` del DF final del avance 1. En base a ambas variables se crea un diccionario `{preferencia: [alias1, alias2, ...]}`. Dicho diccionario se añade a `df_yelp_miami` como columna `preferencias_alimenticias`.
3. En base a dicho diccionario se escogen los 5 mejores restaurantes para cada preferencia, según la calificación de `ratings_bayesianos`.
4. **Integración**: Se realiza en un nuevo DF (`df_recomendaciones_x_clientes`), donde a cada cliente de `df_clientes_ciudad_objetivo` se le asignan los 5 mejores restaurantes de `df_yelp_miami`. Como caso especial, para la preferencia "No disponible" se eligen solo en base a la calificación de `rating_bayesiano`.
5. Se genera un CSV final de la integración en la carpeta `Archivos`: `recomendaciones_x_cliente.csv`.
6. Finalmente se utiliza la función `top3_por_preferencia` en caso se quiera evaluar una preferencia diferente a la que tiene el cliente, usando solo el nombre de la preferencia como input.
