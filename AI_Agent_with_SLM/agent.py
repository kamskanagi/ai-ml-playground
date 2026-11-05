import ast
import operator
import re
from langchain_ollama import OllamaLLM
from langchain.tools import tool
from duckduckgo_search import DDGS

# Step 1: Load phi3 via Ollama (text model — no native tool calling required)
llm = OllamaLLM(model="phi3")

# Step 2: Define tools

# The calculator's input comes from the model, and web search results flow into the same
# prompt, so it must never reach eval(). Only numbers and these operators are allowed.
BINARY_OPS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
}
UNARY_OPS = {ast.UAdd: operator.pos, ast.USub: operator.neg}
MAX_EXPONENT = 100  # stops inputs like 9**9**9 from hanging the process

def evaluate_arithmetic(node: ast.AST) -> int | float:
    if isinstance(node, ast.Expression):
        return evaluate_arithmetic(node.body)
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY_OPS:
        left = evaluate_arithmetic(node.left)
        right = evaluate_arithmetic(node.right)
        if isinstance(node.op, ast.Pow) and abs(right) > MAX_EXPONENT:
            raise ValueError(f"exponent larger than {MAX_EXPONENT}")
        return BINARY_OPS[type(node.op)](left, right)
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPS:
        return UNARY_OPS[type(node.op)](evaluate_arithmetic(node.operand))
    raise ValueError(f"unsupported expression element: {type(node).__name__}")

@tool
def calculator(expression: str) -> str:
    """Evaluates an arithmetic expression using numbers, parentheses and + - * / // % **."""
    try:
        # Small models often wrap the input in quotes or backticks.
        cleaned = expression.strip().strip("`'\"")
        return str(evaluate_arithmetic(ast.parse(cleaned, mode="eval")))
    except Exception as e:
        return f"Error: {str(e)}"

@tool
def web_search(query: str) -> str:
    """Searches the web using DuckDuckGo and returns the top 3 result snippets."""
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=3))
        if not results:
            return "No results found."
        return "\n\n".join(
            f"[{r['title']}]\n{r['body']}" for r in results
        )
    except Exception as e:
        return f"Search error: {str(e)}"

@tool
def summarise(text: str) -> str:
    """Summarises a long piece of text into a few concise sentences."""
    prompt = f"Summarise the following text in 2-3 sentences:\n\n{text}"
    return llm.invoke(prompt)

tools = {
    calculator.name: calculator,
    web_search.name: web_search,
    summarise.name: summarise,
}

# Step 3: ReAct prompt — instructs phi3 to output Thought/Action/Action Input pattern
REACT_PROMPT = """You are a helpful local AI assistant. Answer the user's question using the available tools.

Available tools:
- calculator: Evaluates an arithmetic expression with + - * / // % ** (e.g. "245 * 18 / 5")
- web_search: Searches the web for current information (e.g. "latest Python release")
- summarise: Summarises a long piece of text into a few sentences

Respond in this loop until you have the answer:
Thought: <your reasoning>
Action: <tool name>
Action Input: <input for the tool>
Observation: <tool result will be inserted here>

When you have enough information, output:
Thought: I now know the final answer.
Final Answer: <your answer>

{history}Question: {question}
"""

def format_history(history: list[tuple[str, str]]) -> str:
    if not history:
        return ""
    lines = []
    for question, answer in history:
        lines.append(f"Previous Q: {question}\nPrevious A: {answer}\n")
    return "\n".join(lines) + "\n"

def run_agent(question: str, history: list[tuple[str, str]], max_steps: int = 6) -> str:
    prompt = REACT_PROMPT.format(
        history=format_history(history),
        question=question,
    )

    for step in range(max_steps):
        output = llm.invoke(prompt)
        print(f"\n[Step {step + 1}]\n{output}")

        if "Final Answer:" in output:
            return output.split("Final Answer:")[-1].strip()

        action_match = re.search(r"Action:\s*(.+)", output)
        input_match = re.search(r"Action Input:\s*(.+)", output)

        if action_match and input_match:
            action = action_match.group(1).strip()
            action_input = input_match.group(1).strip()

            observation = (
                tools[action].invoke(action_input)
                if action in tools
                else f"Unknown tool: {action}"
            )
            print(f"[Tool] {action}({action_input!r}) → {observation}")
            prompt += output + f"\nObservation: {observation}\n"
        else:
            return output

    return "Max steps reached without a final answer."


if __name__ == "__main__":
    print("Local phi3 Agent — type 'exit' or press Ctrl-C to quit.\n")
    history: list[tuple[str, str]] = []

    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye.")
            break

        if not question:
            continue
        if question.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        answer = run_agent(question, history)
        print(f"\nAgent: {answer}\n")
        history.append((question, answer))
