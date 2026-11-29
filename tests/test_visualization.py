
"""
Unit tests for Vega-Lite visualization generation.
"""

import pandas as pd
import pytest

from src.state import ChartState
from src.visualization import (
    build_vega_lite_spec,
    VisualizationError
)


@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Month": ["Jan", "Feb", "Mar"],
        "Revenue": [12000, 15000, 18000],
        "Profit": [4000, 5000, 6500]
    })


def test_bar_chart_generation(sample_data):
    state = ChartState(
        chart_type="bar",
        x_field="Month",
        y_field="Revenue"
    )

    spec = build_vega_lite_spec(sample_data, state)

    assert spec["mark"]["type"] == "bar"
    assert spec["encoding"]["x"]["field"] == "Month"
    assert spec["encoding"]["y"]["field"] == "Revenue"


def test_line_chart_generation(sample_data):
    state = ChartState(
        chart_type="line",
        x_field="Month",
        y_field="Revenue",
        color="green",
        title="Revenue Growth"
    )

    spec = build_vega_lite_spec(sample_data, state)

    assert spec["mark"]["type"] == "line"
    assert spec["mark"]["color"] == "green"
    assert spec["title"] == "Revenue Growth"


def test_scatter_chart_generation(sample_data):
    state = ChartState(
        chart_type="scatter",
        x_field="Profit",
        y_field="Revenue"
    )

    spec = build_vega_lite_spec(sample_data, state)

    assert spec["mark"]["type"] == "circle"
    assert spec["encoding"]["x"]["type"] == "quantitative"


def test_invalid_column_rejected(sample_data):
    state = ChartState(
        x_field="Unknown",
        y_field="Revenue"
    )

    with pytest.raises(VisualizationError):
        build_vega_lite_spec(sample_data, state)


def test_non_numeric_y_rejected(sample_data):
    state = ChartState(
        x_field="Revenue",
        y_field="Month"
    )

    with pytest.raises(VisualizationError):
        build_vega_lite_spec(sample_data, state)


def test_empty_dataset_rejected():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    with pytest.raises(VisualizationError):
        build_vega_lite_spec(
            pd.DataFrame(),
            state
        )
