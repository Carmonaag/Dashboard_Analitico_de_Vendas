import numpy as np
import pandas as pd
import pytest

from data.generate_sample_data import generate_data
from utils.analytics import (
    calculate_kpis,
    get_region_heatmap_data,
    get_sales_by_category,
    get_sales_evolution,
    get_sales_forecast,
    get_top_products,
    get_trend_analysis,
)
from utils.data_processor import process_data


@pytest.fixture
def sample_df():
    return process_data(generate_data(n_records=200))


def test_calculate_kpis(sample_df):
    """Testa o cálculo de KPIs."""
    receita_total, total_vendas, ticket_medio = calculate_kpis(sample_df)
    assert isinstance(receita_total, (int, float, np.floating))
    assert isinstance(total_vendas, (int, float, np.integer))
    assert isinstance(ticket_medio, (int, float, np.floating))
    assert receita_total > 0
    assert total_vendas > 0
    assert ticket_medio > 0


def test_get_sales_evolution(sample_df):
    """Testa a obtenção da evolução de vendas."""
    sales_evolution = get_sales_evolution(sample_df)
    assert isinstance(sales_evolution, pd.DataFrame)
    assert not sales_evolution.empty


def test_get_sales_by_category(sample_df):
    """Testa a obtenção de vendas por categoria."""
    sales_by_category = get_sales_by_category(sample_df)
    assert isinstance(sales_by_category, pd.DataFrame)
    assert not sales_by_category.empty


def test_get_top_products(sample_df):
    """Testa a obtenção do top 10 produtos."""
    top_products = get_top_products(sample_df)
    assert isinstance(top_products, pd.DataFrame)
    assert len(top_products) <= 10


def test_get_region_heatmap_data(sample_df):
    """Testa a obtenção de dados para o mapa de calor por região."""
    region_heatmap_data = get_region_heatmap_data(sample_df)
    assert isinstance(region_heatmap_data, pd.DataFrame)
    assert not region_heatmap_data.empty


def test_get_trend_analysis(sample_df):
    """Testa a obtenção da análise de tendência."""
    daily_sales, trend_line = get_trend_analysis(sample_df)
    assert isinstance(daily_sales, pd.DataFrame)
    assert trend_line is not None


def test_get_sales_forecast(sample_df):
    """Testa a obtenção da previsão de vendas."""
    daily_sales, trend_line, future_days, future_sales = get_sales_forecast(sample_df)
    assert isinstance(daily_sales, pd.DataFrame)
    assert trend_line is not None
    assert future_days is not None
    assert future_sales is not None
