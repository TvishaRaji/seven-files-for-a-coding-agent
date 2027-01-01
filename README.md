# Seven files for a coding agent

Two images named Screenshot.png want the same destination. Which wins? Neither. This example shows how to carry a product decision across coding sessions.

Run from this folder with Python 3, without optimizations:

    python3 check.py

The five checks simulate file moves using sets in memory. No filesystem access, AI account or dependencies required. This is a tiny example, not a file manager or a benchmark of an agent.

1. [AGENTS.md](AGENTS.md) points to the other files. Tell your agent to read it explicitly if needed.
2. [PRODUCT.md](PRODUCT.md) defines scope.
3. [DESIGN.md](DESIGN.md) explains preview and failure states.
4. [DECISIONS.md](DECISIONS.md) records why overwriting is blocked.
5. [EDGE_CASES.md](EDGE_CASES.md) lists inputs and actions.
6. [EVALS.md](EVALS.md) adds UI checks for a future implementation. Only the five logic tests in check.py were run.
7. [HANDOFF.md](HANDOFF.md) gives the next session a starting task.

To adapt this, replace the fictional example with one decision your team keeps revisiting. Write a test that fails if the decision is reversed.
