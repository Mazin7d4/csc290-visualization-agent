
"""
Unit tests for structured visualization actions.
"""

import pytest

from src.state import ChartState
from src.actions import apply_actions, InvalidAction


def test_multiple_actions():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    actions = [
        {"action": "set_chart_type", "value": "line"},
        {"action": "set_color", "value": "green"},
        {"action": "set_title", "value": "Revenue Growth"}
    ]

    result = apply_actions(
        state,
        actions,
        ["Month", "Revenue"]
    )

    assert result.chart_type == "line"
    assert result.color == "green"
    assert result.title == "Revenue Growth"
    assert len(result.get_history()) == 3


def test_original_state_preserved():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    result = apply_actions(
        state,
        [{"action": "set_chart_type", "value": "line"}],
        ["Month", "Revenue"]
    )

    assert state.chart_type == "bar"
    assert result.chart_type == "line"
    assert state.get_history() == []


def test_invalid_chart_type():
    state = ChartState()

    with pytest.raises(InvalidAction):
        apply_actions(
            state,
            [{"action": "set_chart_type", "value": "3d"}],
            ["Month", "Revenue"]
        )


def test_invalid_column():
    state = ChartState()

    with pytest.raises(InvalidAction):
        apply_actions(
            state,
            [{"action": "set_x", "value": "Unknown"}],
            ["Month", "Revenue"]
        )


def test_invalid_action_preserves_original():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    actions = [
        {"action": "set_color", "value": "green"},
        {"action": "set_chart_type", "value": "invalid"}
    ]

    with pytest.raises(InvalidAction):
        apply_actions(
            state,
            actions,
            ["Month", "Revenue"]
        )

    assert state.color == "blue"
    assert state.chart_type == "bar"
    assert state.get_history() == []


def test_axis_updates():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    result = apply_actions(
        state,
        [
            {"action": "set_x", "value": "Orders"},
            {"action": "set_y", "value": "Profit"}
        ],
        ["Month", "Revenue", "Orders", "Profit"]
    )

    assert result.x_field == "Orders"
    assert result.y_field == "Profit"
