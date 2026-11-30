
import os

import pytest

pytestmark = pytest.mark.skipif(
    os.getenv("RUN_NVIDIA_INTEGRATION_TESTS") != "1",
    reason="Set RUN_NVIDIA_INTEGRATION_TESTS=1 to call the NVIDIA API.",
)

from src.agent import plan_actions
from src.state import ChartState


def test_nemotron():
    state = ChartState(
        x_field="Month",
        y_field="Revenue"
    )

    actions = plan_actions(
        "Change to a green line chart",
        state,
        ["Month", "Revenue"]
    )

    print("Nemotron generated:", actions)

    assert {"action": "set_chart_type", "value": "line"} in actions
    assert {"action": "set_color", "value": "green"} in actions
