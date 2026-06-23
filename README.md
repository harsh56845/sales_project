# Sales Project

A data pipeline project for processing sales data using the Medallion Architecture pattern (Bronze, Silver, Gold layers).

## Project Structure

- **src/**: Pipeline scripts (bronze.py, silver.py, gold.py)
- **resources/**: Configuration files
- **tests/**: Unit tests
- **data/**: Sample data files
- **.github/workflows/**: CI/CD configurations
- **databricks.yml**: Databricks bundle configuration
- **requirements.txt**: Python dependencies

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run tests:
   ```bash
   pytest tests/
   ```

## Pipeline Layers

- **Bronze**: Raw data ingestion
- **Silver**: Data cleaning and transformation
- **Gold**: Aggregated business data ready for analysis
