import ast
from pathlib import Path


class CalculatorTool:
    allowed_nodes = (
        ast.Expression,
        ast.BinOp,
        ast.UnaryOp,
        ast.Num,
        ast.Add,
        ast.Sub,
        ast.Mult,
        ast.Div,
        ast.Mod,
        ast.Pow,
        ast.USub,
        ast.UAdd,
        ast.FloorDiv,
        ast.Load,
        ast.Constant,
    )

    def run(self, expression: str) -> str:
        try:
            node = ast.parse(expression, mode="eval")
            for subnode in ast.walk(node):
                if not isinstance(subnode, self.allowed_nodes):
                    return "Error: unsupported expression"
            result = eval(compile(node, "<calculator>", "eval"), {"__builtins__": {}})
            return str(result)
        except Exception as exc:  # noqa: BLE001
            return f"Error: {exc}"


class SummarizerTool:
    def run(self, text: str, max_sentences: int = 2) -> str:
        sentences = [s.strip() for s in text.replace("\n", " ").split(".") if s.strip()]
        if not sentences:
            return ""
        summary = ". ".join(sentences[:max_sentences])
        if not summary.endswith("."):
            summary += "."
        return summary


class FileWriterTool:
    def run(self, path: str, content: str) -> str:
        file_path = Path(path)
        file_path.parent.mkdir(parents=True, exist_ok=True)
        file_path.write_text(content, encoding="utf-8")
        return str(file_path)
