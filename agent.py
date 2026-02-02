import os
from dataclasses import dataclass

from tools import CalculatorTool, FileWriterTool, SummarizerTool
from utils import ensure_outputs_dir, parse_goal, rule_based_plan


@dataclass
class AgentResult:
    final_answer: str
    trace: list[str]


class MiniAgent:
    def __init__(self) -> None:
        self.calculator = CalculatorTool()
        self.summarizer = SummarizerTool()
        self.file_writer = FileWriterTool()

    def run(self, goal: str) -> dict:
        trace: list[str] = []
        trace.append(f"Received goal: {goal}")

        parsed = parse_goal(goal)
        trace.append(f"Parsed goal: {parsed}")

        plan = self._create_plan(parsed, trace)
        trace.append("Plan created:")
        for step in plan:
            trace.append(f"  - {step}")

        ensure_outputs_dir()
        trace.append("Ensured outputs/ directory exists.")

        tool_outputs: list[str] = []
        if parsed.get("math_expression"):
            math_expr = parsed["math_expression"]
            trace.append(f"Using calculator tool on: {math_expr}")
            result = self.calculator.run(math_expr)
            tool_outputs.append(f"Calculator result for '{math_expr}': {result}")

        summary_text = parsed.get("summary_text") or goal
        trace.append("Using summarizer tool.")
        summary = self.summarizer.run(summary_text)
        tool_outputs.append(f"Summary: {summary}")

        output_body = "\n".join(tool_outputs)
        filename = "outputs/agent_output.txt"
        trace.append(f"Using file writer tool to save output to {filename}.")
        saved_path = self.file_writer.run(filename, output_body)
        tool_outputs.append(f"Wrote output to {saved_path}")

        final_answer = self._build_final_answer(parsed, plan, tool_outputs)
        trace.append("Final answer assembled.")

        return AgentResult(final_answer=final_answer, trace=trace).__dict__

    def _create_plan(self, parsed_goal: dict, trace: list[str]) -> list[str]:
        api_key = os.getenv("OPENAI_API_KEY") or os.getenv("ANTHROPIC_API_KEY")
        if api_key:
            trace.append("LLM key detected, but using rule-based planner for demo.")
        else:
            trace.append("No LLM key detected; using rule-based planner.")
        return rule_based_plan(parsed_goal)

    @staticmethod
    def _build_final_answer(parsed_goal: dict, plan: list[str], tool_outputs: list[str]) -> str:
        lines = [
            "Goal Understanding:",
            f"- Original goal: {parsed_goal.get('original', '')}",
            "",
            "Plan:",
        ]
        lines.extend([f"- {step}" for step in plan])
        lines.append("")
        lines.append("Tool Outputs:")
        lines.extend([f"- {output}" for output in tool_outputs])
        lines.append("")
        lines.append("Next Steps:")
        lines.append("- Review the outputs file for saved details.")
        return "\n".join(lines)
