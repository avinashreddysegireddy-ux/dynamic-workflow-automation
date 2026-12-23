# Dynamic Workflow Automation

A small engine that runs business processes defined in JSON.

## Run
    python workflow_engine.py
    python workflow_engine.py my_workflow.json

Needs Python 3.8 or later. No extra libraries.

## How it works
- `inputs`: values asked from the user (`text` or `number`)
- `start`: id of the first step
- Action step: `action` (`log`, `set`, `notify`), `params`, `next`
- Decision step: `condition`, `if_true`, `if_false`

To add an action, write a function with `@action("name")`.
`notify` only prints a message; it does not send anything.
