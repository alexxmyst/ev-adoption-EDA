# Secure Database ETL Pipeline (Python & PostgreSQL)

## Project Overview
This project demonstrates a production-ready, secure data ingestion and preprocessing pipeline (ETL) built with Python and PostgreSQL. It extracts raw data about Electric Vehicle (EV) adoption and behavior from a CSV file and applies statistical data cleaning techniques using the Pandas library. 

## Key Features
* **Secure Database Connectivity:** Establishes a secure connection between Python and a local PostgreSQL instance using `SQLAlchemy` and `psycopg2`.
* **Environment Variable Configuration:** Implements `python-dotenv` to manage sensitive configurations (`DB_PASSWORD`, `DB_USER`, etc.) via a hidden `.env` file.
* **Exploratory Data Analysis (EDA):** Uses Pandas to scan the raw dataset for missing values, structural anomalies, and data distribution.
* **Data Cleaning:** Handles missing records using statistical median imputation (preserving data variance) and removes duplicates.
* **Automated Table Creation:** Leverages Pandas `to_sql` engine to systematically map Python DataFrames into clean relational SQL tables.

## Project Structure
```text
├── main.py             # Main ETL script
├── .env.example        # Template for environment variables (tracked by Git)
├── .gitignore          # Rules to exclude files 
└── README.md           # Project documentation