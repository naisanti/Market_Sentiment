# Market Sentiment – Extracción de datos IBKR mediante API

Este proyecto procesa datos de trading desde una base maestra en Excel y genera
un archivo de salida con dos hojas:

- Registry Output
- Companies Output

El script:
- Lee la base maestra sin modificarla.
- Procesa únicamente filas con Status = "Pending".
- Descarga datos desde IBKR (TWS o IB Gateway).
- Exporta resultados en un único archivo Excel.

## Requisitos

- Python
- TWS o IB Gateway ejecutándose
- Archivo Market_Sentiment_DB_example.xlsx en /Input_Example

## Instalación

1. Crear entorno virtual:
   python -m venv venv
   venv\Scripts\activate  (Windows)

2. Instalar dependencias:
   pip install -r requirements.txt

3. Crear archivo .env basado en .env.example

## Ejecución

python src/main.py

## Output

Output_Example es un documento ejemplo de el output del código.