import pandas as pd

from data.generate_sample_data import generate_data
from utils import cache
from utils.data_processor import load_or_generate_data, process_data


def test_load_or_generate_data_fallback(tmp_path):
    """Gera dados sintéticos quando o CSV padrão não existe."""
    df = load_or_generate_data(tmp_path / "missing.csv", n_records=50)
    assert isinstance(df, pd.DataFrame)
    assert len(df) == 50


def test_process_data():
    """Testa o processamento de dados."""
    df = process_data(generate_data(n_records=40))
    assert "mes" in df.columns
    assert "ano" in df.columns


def test_cache_graceful_fallback_without_redis_url():
    """Não deve falhar quando REDIS_URL não está configurada."""
    assert cache._init_redis_client(None) is None
    assert cache.get_cache_key({"region": "Sul"}) == cache.get_cache_key({"region": "Sul"})
