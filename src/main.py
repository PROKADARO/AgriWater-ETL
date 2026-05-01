import pandas as pd
import requests
import os


def run_agriwater_etl():
    print("--- Starting AgriWater-Iberia ETL (Algarve Region) ---")

    # 1. Extract
    url = "https://api.open-meteo.com/v1/forecast?latitude=37.0179&longitude=-7.9308&daily=temperature_2m_max,precipitation_sum,et0_fao_evapotranspiration&timezone=auto"
    response = requests.get(url)
    df = pd.DataFrame(response.json()['daily'])

    # 2. Transform
    df.rename(columns={
        'time': 'date',
        'temperature_2m_max': 'max_temp_c',
        'precipitation_sum': 'rain_mm',
        'et0_fao_evapotranspiration': 'evaporation_mm'
    }, inplace=True)
    df['net_water_need_mm'] = df['evaporation_mm'] - df['rain_mm']

    # 3. Load
    os.makedirs('data/processed', exist_ok=True)
    df.to_csv('data/processed/output.csv', index=False)
    print("Success: output.csv created for AgriWater project!")


if __name__ == "__main__":
    run_agriwater_etl()
