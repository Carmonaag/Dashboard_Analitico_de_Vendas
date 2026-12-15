import hashlib
import io
import json
import logging

import pandas as pd
import redis
from config import settings

logger = logging.getLogger(__name__)


def _init_redis_client(url: str | None):
    if not url:
        logger.info("REDIS_URL não configurada; cache Redis desativado.")
        return None
    try:
        client = redis.from_url(url)
        client.ping()
        logger.info("Conexão com o Redis estabelecida com sucesso.")
        return client
    except (redis.exceptions.RedisError, ValueError, TypeError) as e:
        logger.warning(f"Não foi possível conectar ao Redis: {e}")
        return None


redis_client = _init_redis_client(settings.REDIS_URL)


def get_cache_key(filters):
    """Cria uma chave de cache única a partir dos filtros."""
    serialized_filters = json.dumps(filters, sort_keys=True, default=str).encode("utf-8")
    return hashlib.sha256(serialized_filters).hexdigest()


def get_from_cache(key):
    """Busca dados do cache Redis."""
    if redis_client is None:
        return None

    try:
        cached_data = redis_client.get(key)
        if cached_data:
            raw_json = json.loads(cached_data)
            return pd.read_json(io.StringIO(raw_json), orient="split")
    except (redis.exceptions.RedisError, ValueError, TypeError) as e:
        logger.warning(f"Erro ao ler do cache Redis: {e}")
    return None


def set_to_cache(key, df, expiration_time=3600):
    """Armazena um DataFrame no cache Redis."""
    if redis_client is None:
        return

    try:
        data_to_cache = df.to_json(date_format="iso", orient="split")
        redis_client.setex(key, expiration_time, json.dumps(data_to_cache))
    except (redis.exceptions.RedisError, ValueError, TypeError) as e:
        logger.warning(f"Erro ao armazenar dados no cache: {e}")
