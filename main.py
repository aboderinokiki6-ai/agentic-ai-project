import sys

from agent import MiniAgent


def main() -> int:
    if len(sys.argv) < 2:
        print('Usage: python main.py "goal here"')
        return 1

    goal = " ".join(sys.argv[1:]).strip()
    agent = MiniAgent()
    result = agent.run(goal)

    print("Final Answer:\n")
    print(result["final_answer"])

    print("\nTrace Log:\n")
    for entry in result["trace"]:
        print(f"- {entry}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
