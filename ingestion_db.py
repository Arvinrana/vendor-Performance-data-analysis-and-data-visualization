import os
import pandas as pd
from sqlalchemy import create_engine
import logging
import time
import urllib.parse

# --- Logging setup ---
logging.basicConfig(
    filename="logs/ingestion_db.log",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    filemode="a"
)

# --- MySQL connection ---
password = "arvin@rana1234"
encoded_password = urllib.parse.quote_plus(password)
engine = create_engine(f"mysql+pymysql://root:{encoded_password}@127.0.0.1/vendor_performance")

# --- CSV folder path ---
folder_path = r"D:\end to end project\data"

def ingest_db(df, table_name, engine):
    """Ingests the dataframe into the database."""
    logging.info(f"Ingesting '{table_name}' into database.")
    try:
        df.to_sql(table_name, con=engine, if_exists='replace', index=False)
        logging.info(f"Successfully ingested '{table_name}'.")
    except Exception as e:
        logging.error(f"Failed to ingest '{table_name}': {e}")

def load_raw_data():
    """Loads CSV files as dataframes and ingests them into the database."""
    start = time.time()
    if not os.path.exists(folder_path):
        logging.error(f"Folder not found: {folder_path}")
        return

    for file in os.listdir(folder_path):
        if file.endswith(".csv"):
            file_path = os.path.join(folder_path, file)
            try:
                logging.info(f"Reading file: {file_path}")
                df = pd.read_csv(file_path)
                table_name = os.path.splitext(file)[0]
                ingest_db(df, table_name, engine)
            except Exception as e:
                logging.error(f"Error processing file '{file}': {e}")
                
    end = time.time()
    total_time_minutes = (end - start) / 60
    logging.info('-----------------------Ingestion completed----------------------------')
    logging.info(f"Total time taken: {total_time_minutes:.2f} minutes")

if __name__ == "__main__":
    load_raw_data()
