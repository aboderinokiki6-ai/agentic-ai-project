# mini-agent-pow

mini-agent-pow is a tiny, pure-Python agent demo. It parses a goal, generates a
step-by-step plan, runs multiple tools (calculator, summarizer, file writer),
and prints both the final answer and a trace log of actions.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py "Summarize: Build a landing page for the new product. Also compute 12 * 8."
```

## Example commands

```bash
python main.py "Summarize: Draft a product update for Q4 and compute 5 + 7."
python main.py "Compute 44 / 11 and summarize: The quick brown fox jumps over the lazy dog."
python main.py "Draft a plan for improving onboarding; summary: Keep it friendly and short."
```

## Outputs

The agent saves tool outputs to `outputs/agent_output.txt`. The `outputs/`
folder is created automatically when the agent runs.
