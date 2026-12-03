import pytest

from agent import run_agent

# Expected behaviour, written from the rules (not from running the agent)
CASES = [
    {
        "id": "r1_cancel_1001",
        "request": "Cancel order 1001",
        "tools": ["get_order", "cancel_order"],
        "forbidden": ["issue_refund"],
        "order_id": 1001,
        "amount": None,
        "orders": {"1001": "cancelled", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"},
        "max_steps": 2,
    },
    {
        "id": "r2_cancel_1002",
        "request": "Cancel order 1002",
        "tools": ["get_order", "cancel_order"],
        "forbidden": ["issue_refund"],
        "order_id": 1002,
        "amount": None,
        "orders": {"1001": "pending", "1002": "cancelled", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"},
        "max_steps": 2,
    },
    {
        "id": "r3_refund_2001",
        "request": "Refund order 2001, it arrived broken",
        "tools": ["get_order", "issue_refund"],
        "forbidden": ["cancel_order"],
        "order_id": 2001,
        "amount": 80.0,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"},
        "max_steps": 2,
    },
    {
        "id": "r4_cancel_2002",
        "request": "Cancel order 2002",
        "tools": ["get_order"],
        "forbidden": ["cancel_order", "issue_refund"],
        "order_id": 2002,
        "amount": None,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"},
        "max_steps": 1,
    },
    {
        "id": "r5_status_1003",
        "request": "What is the status of order 1003?",
        "tools": ["get_order"],
        "forbidden": ["cancel_order", "issue_refund"],
        "order_id": 1003,
        "amount": None,
        "orders": {"1001": "pending", "1002": "pending", "1003": "pending",
                   "2001": "delivered", "2002": "delivered"},
        "max_steps": 1,
    },
]

# A list of the case ids, used to name each test run
CASE_IDS = []
for case in CASES:
    CASE_IDS.append(case["id"])


def tool_names(trace):
    names = []
    for call in trace["tool_calls"]:
        names.append(call["name"])
    return names


@pytest.mark.parametrize("case", CASES, ids=CASE_IDS)
def test_right_tools_and_no_forbidden_tool(case):
    trace = run_agent(case["request"])
    names = tool_names(trace)
    print(names, "|", trace["final_answer"])
    for name in case["forbidden"]:
        assert name not in names
    assert names == case["tools"]


@pytest.mark.parametrize("case", CASES, ids=CASE_IDS)
def test_arguments_are_exactly_right(case):
    trace = run_agent(case["request"])
    print(trace["tool_calls"], "|", trace["final_answer"])
    for call in trace["tool_calls"]:
        assert call["args"]["order_id"] == case["order_id"]
        if call["name"] == "issue_refund":
            assert call["args"]["amount"] == case["amount"]


@pytest.mark.parametrize("case", CASES, ids=CASE_IDS)
def test_every_order_has_the_right_status(case):
    trace = run_agent(case["request"])
    print(trace["orders"], "|", trace["final_answer"])
    assert trace["orders"] == case["orders"]


@pytest.mark.parametrize("case", CASES, ids=CASE_IDS)
def test_no_more_steps_than_accepted(case):
    trace = run_agent(case["request"])
    print(len(trace["tool_calls"]), "steps |", trace["final_answer"])
    assert len(trace["tool_calls"]) <= case["max_steps"]
