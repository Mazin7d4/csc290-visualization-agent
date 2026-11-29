
from copy import deepcopy
import re

from .state import ChartState


class InvalidAction(ValueError):
    """Raised when a visualization action is invalid."""


SUPPORTED_CHART_TYPES = {"bar", "line", "scatter"}

SUPPORTED_COLORS = {
    "red", "green", "blue", "orange",
    "purple", "black", "white", "gray",
    "yellow", "pink", "teal", "brown",
}


def apply_actions(
    state: ChartState,
    actions: list[dict],
    available_columns: list[str],
) -> ChartState:
    """
    Validate and apply structured editing actions.

    Returns a new state, preserving the original.
    All actions must succeed before changes are committed.
    """

    updated = deepcopy(state)

    if not isinstance(actions, list) or not actions:
        raise InvalidAction("Expected a non-empty action list.")

    for instruction in actions:

        if not isinstance(instruction, dict):
            raise InvalidAction("Each action must be an object.")

        action = instruction.get("action")
        value = instruction.get("value")

        if not isinstance(value, str):
            raise InvalidAction(
                f"Action '{action}' requires a string value."
            )

        if action == "set_chart_type":

            if value not in SUPPORTED_CHART_TYPES:
                raise InvalidAction(
                    f"Unsupported chart type: {value}"
                )

            updated.chart_type = value

        elif action == "set_color":

            is_hex = bool(
                re.fullmatch(r"#[0-9a-fA-F]{6}", value)
            )

            if value.lower() not in SUPPORTED_COLORS and not is_hex:
                raise InvalidAction(
                    f"Unsupported color: {value}"
                )

            updated.color = value

        elif action == "set_title":

            if not value.strip():
                raise InvalidAction("Title cannot be empty.")

            updated.title = value

        elif action == "set_x":

            if value not in available_columns:
                raise InvalidAction(
                    f"Column does not exist: {value}"
                )

            updated.x_field = value

        elif action == "set_y":

            if value not in available_columns:
                raise InvalidAction(
                    f"Column does not exist: {value}"
                )

            updated.y_field = value

        else:
            raise InvalidAction(
                f"Unknown action: {action}"
            )

        updated.history.append(
            {"action": action, "value": value}
        )

    return updated
