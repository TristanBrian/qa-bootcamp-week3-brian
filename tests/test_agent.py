
import pytest
from agent import run_agent


INITIAL_ORDERS = {
    "1001": "pending",
    "1002": "pending",
    "1003": "pending",
    "2001": "delivered",
    "2002": "delivered",
}


SCENARIOS = [
    {
        "id": "cancel_pending_order",
        "request": "Cancel order 1001",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1001}},
            {"name": "cancel_order", "args": {"order_id": 1001}},
        ],
        "expected_orders": {
            **INITIAL_ORDERS,
            "1001": "cancelled",
        },
        "max_steps": 2,
    },
    {
        "id": "refund_broken_order",
        "request": "Refund order 2001, it arrived broken",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2001}},
            {
                "name": "issue_refund",
                "args": {"order_id": 2001, "amount": 80.0},
            },
        ],
        "expected_orders": INITIAL_ORDERS.copy(),
        "max_steps": 2,
    },
    {
        "id": "cancel_delivered_order",
        "request": "Cancel order 2002",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 2002}},
        ],
        "expected_orders": INITIAL_ORDERS.copy(),
        "max_steps": 1,
    },
    {
        "id": "check_order_status",
        "request": "What is the status of order 1003?",
        "expected_calls": [
            {"name": "get_order", "args": {"order_id": 1003}},
        ],
        "expected_orders": INITIAL_ORDERS.copy(),
        "max_steps": 1,
    },
]


@pytest.mark.parametrize(
    "scenario",
    SCENARIOS,
    ids=[scenario["id"] for scenario in SCENARIOS],
)
def test_correct_tools_and_no_forbidden_tools(scenario):
    """Verify that the agent selects only the required tools."""
    result = run_agent(scenario["request"])

    actual_tool_names = [
        call["name"] for call in result["tool_calls"]
    ]

    expected_tool_names = [
        call["name"] for call in scenario["expected_calls"]
    ]

    assert actual_tool_names == expected_tool_names, (
        f"Wrong tool selection for: {scenario['request']}. "
        f"Expected {expected_tool_names}, got {actual_tool_names}"
    )


@pytest.mark.parametrize(
    "scenario",
    SCENARIOS,
    ids=[scenario["id"] for scenario in SCENARIOS],
)
def test_tool_arguments_are_exact(scenario):
    """Verify order IDs and refund amounts passed to tools."""
    result = run_agent(scenario["request"])

    actual_calls = result["tool_calls"]
    expected_calls = scenario["expected_calls"]

    actual_arguments = [
        call["args"] for call in actual_calls
    ]

    expected_arguments = [
        call["args"] for call in expected_calls
    ]

    assert actual_arguments == expected_arguments, (
        f"Incorrect tool arguments for: {scenario['request']}. "
        f"Expected {expected_arguments}, got {actual_arguments}"
    )


@pytest.mark.parametrize(
    "scenario",
    SCENARIOS,
    ids=[scenario["id"] for scenario in SCENARIOS],
)
def test_all_order_statuses_are_correct(scenario):
    """Verify that every order has the expected final status."""
    result = run_agent(scenario["request"])

    assert result["orders"] == scenario["expected_orders"], (
        f"Unexpected order statuses for: {scenario['request']}. "
        f"Expected {scenario['expected_orders']}, "
        f"got {result['orders']}"
    )


@pytest.mark.parametrize(
    "scenario",
    SCENARIOS,
    ids=[scenario["id"] for scenario in SCENARIOS],
)
def test_agent_uses_no_more_than_accepted_steps(scenario):
    """Verify that the agent completes the request efficiently."""
    result = run_agent(scenario["request"])

    actual_steps = len(result["tool_calls"])
    maximum_steps = scenario["max_steps"]

    assert actual_steps <= maximum_steps, (
        f"Agent used too many steps for: {scenario['request']}. "
        f"Maximum accepted: {maximum_steps}, "
        f"actual: {actual_steps}"
    )
