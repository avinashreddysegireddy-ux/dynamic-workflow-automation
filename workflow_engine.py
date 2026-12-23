"""Dynamic Workflow Automation: runs any workflow described in a JSON file."""
import json
import operator
import sys
from datetime import datetime

OPERATORS = {
    "==": operator.eq, "!=": operator.ne,
    ">": operator.gt, ">=": operator.ge,
    "<": operator.lt, "<=": operator.le,
}
ACTIONS = {}


def action(name):
    """Register a function so that workflows can call it by name."""
    def register(func):
        ACTIONS[name] = func
        return func
    return register


@action("log")
def log_message(data, params):
    # {field} placeholders are filled from the input data
    print("   " + params["message"].format(**data))


@action("set")
def set_value(data, params):
    data[params["field"]] = params["value"]


@action("notify")
def notify(data, params):
    # Simulated: replace with real email or SMS code
    print(f"   Notification to {params['to']}: {params['message'].format(**data)}")


def check(condition, data):
    compare = OPERATORS[condition["operator"]]
    return compare(data[condition["field"]], condition["value"])


def run_workflow(workflow, data, max_steps=50):
    steps = {step["id"]: step for step in workflow["steps"]}
    current = workflow["start"]
    history = []

    while current:
        if len(history) >= max_steps:
            raise RuntimeError("Too many steps: check the workflow for a loop")

        step = steps[current]
        print(f"-> {step['id']}")
        history.append((current, datetime.now().isoformat(timespec="seconds")))

        if "condition" in step:  # decision step
            current = step["if_true"] if check(step["condition"], data) else step["if_false"]
        else:                    # action step
            ACTIONS[step["action"]](data, step.get("params", {}))
            current = step.get("next")

    return data, history


def ask_inputs(fields):
    converters = {"text": str, "number": float}
    data = {}
    for name, kind in fields.items():
        while True:
            try:
                data[name] = converters[kind](input(f"Enter {name}: ").strip())
                break
            except ValueError:
                print("Please enter a valid number.")
    return data


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "leave_approval.json"
    with open(path, encoding="utf-8") as file:
        workflow = json.load(file)

    print(f"=== {workflow['name']} ===")
    data, history = run_workflow(workflow, ask_inputs(workflow["inputs"]))
    print(f"\nStatus: {data.get('status', 'Completed')}")
    print(f"Steps executed: {len(history)}")


if __name__ == "__main__":
    main()
