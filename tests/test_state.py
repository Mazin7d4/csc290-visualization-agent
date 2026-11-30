
"""
Unit tests for visualization state management.
"""

from src.state import ChartState


def test_default_chart_state():
    state = ChartState()

    assert state.chart_type == "bar"
    assert state.x_field is None
    assert state.y_field is None
    assert state.color == "blue"
    assert state.get_history() == []


def test_custom_chart_state():
    state = ChartState(
        chart_type="line",
        x_field="Month",
        y_field="Revenue",
        title="Monthly Revenue",
        color="green"
    )

    config = state.get_config()

    assert config["chart_type"] == "line"
    assert config["x_field"] == "Month"
    assert config["y_field"] == "Revenue"
    assert config["title"] == "Monthly Revenue"
    assert config["color"] == "green"


def test_history_returns_copy():
    state = ChartState()

    state.history.append({
        "action": "set_color",
        "value": "red"
    })

    history = state.get_history()
    history[0]["value"] = "changed"
    history.append({
        "action": "set_title",
        "value": "Test"
    })

    assert len(state.get_history()) == 1
    assert state.get_history()[0]["value"] == "red"
