pandas==2.2.1
requests==2.31.0
numpy==1.26.4
# Plus other sub-dependencies required by pandas
@'
# AgriWater-Iberia: Open Data ETL Project

## Overview
This is a professional ETL (Extract, Transform, Load) pipeline developed as a prototype for **AgriWater-Iberia**. It automates the collection and processing of environmental data for citrus farming in the **Algarve** region.

## Project Structure
- `src/main.py`: The core Python script that handles the ETL process.
- `data/processed/output.csv`: The final transformed dataset with real-time weather data.
- `requirements.txt`: List of Python libraries required to run the project.
- `README.md`: Project documentation.

## ETL Workflow Details
1. **Extraction**: Connects to the **Open-Meteo API** to fetch live weather data for Faro, Portugal (Algarve).
2. **Transformation**:
    - Standardized column names for professional use.
    - Calculated **Net Water Need** (Evapotranspiration minus Precipitation).
    - Added high irrigation demand flags.
3. **Loading**: Exports the cleaned and calculated data into a structured CSV format.

## Setup and Installation
1. Ensure Python is installed.
2. Activate your environment: `.\venv\Scripts\Activate`
3. Install dependencies: `pip install -r requirements.txt`
4. Run the pipeline: `python src/main.py`
'@ | Out-File -FilePath README.md -Encoding utf8