import re
from pathlib import Path


def ensure_outputs_dir() -> Path:
    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)
    return output_dir


def parse_goal(goal: str) -> dict:
    math_expression = extract_math_expression(goal)
    summary_text = extract_summary_text(goal)
    return {
        "original": goal,
        "math_expression": math_expression,
        "summary_text": summary_text,
    }


def extract_math_expression(text: str) -> str | None:
    match = re.search(r"([0-9][0-9\\s\\+\\-\\*\\/\\(\\)\\.\\^%]+)", text)
    if match:
        return match.group(1).strip()
    return None


def extract_summary_text(text: str) -> str | None:
    summary_match = re.search(r"summary\\s*:\\s*(.+)", text, re.IGNORECASE)
    if summary_match:
        return summary_match.group(1).strip()
    return None


def rule_based_plan(parsed_goal: dict) -> list[str]:
    plan = [
        "Parse the goal into structured fields.",
        "Generate a step-by-step plan.",
        "Use tools to compute or summarize content.",
        "Save tool outputs to the outputs/ directory.",
        "Assemble the final answer with trace log.",
    ]
    if parsed_goal.get("math_expression"):
        plan.insert(2, "Compute any math expression from the goal.")
    if parsed_goal.get("summary_text"):
        plan.insert(3, "Summarize any provided text snippet.")
    return plan
