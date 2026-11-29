
"""
Visualization rendering module.

Converts a ChartState object into an Altair chart
and a Vega-Lite specification.
"""
from typing import Literal
import altair as alt
import pandas as pd

from .state import ChartState


class VisualizationError(ValueError):
    """Raised when a chart cannot be generated."""

def infer_field_type(
    series: pd.Series
) -> Literal["quantitative", "temporal", "nominal"]:

    if pd.api.types.is_numeric_dtype(series):
        return "quantitative"

    if pd.api.types.is_datetime64_any_dtype(series):
        return "temporal"

    return "nominal"


def validate_chart_state(
    df: pd.DataFrame,
    state: ChartState
) -> None:
    """
    Validate the dataset and chart configuration.
    """

    if df.empty:
        raise VisualizationError(
            "Cannot create a chart from an empty dataset."
        )

    if state.x_field is None:
        raise VisualizationError(
            "X-axis field has not been selected."
        )

    if state.y_field is None:
        raise VisualizationError(
            "Y-axis field has not been selected."
        )

    for column in [state.x_field, state.y_field]:
        if column not in df.columns:
            raise VisualizationError(
                f"Column '{column}' does not exist."
            )

    if not pd.api.types.is_numeric_dtype(
        df[state.y_field]
    ):
        raise VisualizationError(
            "The Y-axis must contain numeric data."
        )

    if state.chart_type not in {
        "bar", "line", "scatter"
    }:
        raise VisualizationError(
            f"Unsupported chart type: {state.chart_type}"
        )


def build_chart(
    df: pd.DataFrame,
    state: ChartState
) -> alt.Chart:
    """
    Build an Altair chart from the current state.

    The state object is not modified.
    """

    validate_chart_state(df, state)

    x_field = state.x_field
    y_field = state.y_field

    assert x_field is not None
    assert y_field is not None

    x_type = infer_field_type(df[x_field])
    y_type = infer_field_type(df[y_field])


    base = alt.Chart(df)

    if state.chart_type == "bar":
        chart = base.mark_bar(
            color=state.color
        )

    elif state.chart_type == "line":
        chart = base.mark_line(
            color=state.color,
            point=True
        )

    elif state.chart_type == "scatter":
        chart = base.mark_circle(
            color=state.color,
            size=90
        )

    chart = chart.encode(
        x=alt.X(
            field=x_field,
            type=x_type,
            title=x_field
        ),
        y=alt.Y(
            field=y_field,
            type=y_type,
            title=y_field
        ),
        tooltip=[
            alt.Tooltip(
                field=x_field,
                type=x_type
            ),
            alt.Tooltip(
                field=y_field,
                type=y_type
            )
        ]
    )


    chart = chart.properties(
        title=state.title,
        height=400
    )

    return chart.interactive()


def build_vega_lite_spec(
    df: pd.DataFrame,
    state: ChartState
) -> dict:
    """
    Generate a Vega-Lite JSON specification
    from the current visualization state.
    """

    chart = build_chart(df, state)

    return chart.to_dict()
