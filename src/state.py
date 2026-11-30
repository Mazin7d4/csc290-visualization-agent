
from copy import deepcopy
from dataclasses import dataclass, field
from typing import Any


@dataclass
class ChartState:
    """
    Represents the current state of a visualization.
    """

    chart_type: str = "bar"
    x_field: str | None = None
    y_field: str | None = None

    title: str = "Untitled Chart"
    color: str = "blue"

    history: list[dict[str, Any]] = field(
        default_factory=list
    )

    def get_config(self) -> dict:
        """Return the current visualization configuration."""

        return {
            "chart_type": self.chart_type,
            "x_field": self.x_field,
            "y_field": self.y_field,
            "title": self.title,
            "color": self.color,
        }

    def get_history(self) -> list[dict[str, Any]]:
        """Return an independent copy of the editing history."""

        return deepcopy(self.history)
