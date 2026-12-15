from pathlib import Path
import pandas as pd

from data.generate_sample_data import generate_data


def load_data(file_path):
    """Carrega os dados de um arquivo CSV."""
    return pd.read_csv(file_path, parse_dates=["data"])


def load_or_generate_data(file_path="data/sales_data.csv", n_records=5000):
    """Carrega o CSV se existir; caso contrário gera dados sintéticos em memória."""
    path = Path(file_path)
    if path.exists():
        return load_data(path)
    return generate_data(n_records=n_records)


def process_data(df):
    """Processa os dados de vendas."""
    df = df.copy()
    df["data"] = pd.to_datetime(df["data"])
    df["mes"] = df["data"].dt.to_period("M").astype(str)
    df["ano"] = df["data"].dt.year
    return df
