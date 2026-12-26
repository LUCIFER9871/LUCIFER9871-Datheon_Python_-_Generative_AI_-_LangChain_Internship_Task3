
import ast
import operator
from pathlib import Path

from ddgs import DDGS
from langchain.tools import tool
from pypdf import PdfReader

# ----------------------------------
# TOOL 1: DUCKDUCKGO WEB SEARCH
# ----------------------------------

@tool
def web_search(query: str) -> str:
    """Search the internet for recent information about a topic."""

    try:
        results = DDGS().text(
            query,
            max_results=5
        )

        if not results:
            return "No search results found."

        output = []

        for index, result in enumerate(results, start=1):
            output.append(
                f"{index}. {result.get('title', 'No title')}\n"
                f"URL: {result.get('href', 'No URL')}\n"
                f"Summary: {result.get('body', 'No summary')}"
            )

        return "\n\n".join(output)

    except Exception as error:
        return f"Search error: {error}"


# ----------------------------------
# TOOL 2: PYTHON CALCULATOR
# ----------------------------------

_ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def safe_calculate(expression: str):
    """Evaluate basic mathematical expressions safely."""

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):
        if isinstance(node, ast.Expression):
            return evaluate(node.body)

        if isinstance(node, ast.Constant):
            if type(node.value) not in (int, float):
                raise ValueError("Only numbers are allowed.")
            return node.value

        if isinstance(node, ast.BinOp):
            operator_type = type(node.op)

            if operator_type not in _ALLOWED_OPERATORS:
                raise ValueError("Operator not allowed.")

            left = evaluate(node.left)
            right = evaluate(node.right)

            if operator_type == ast.Pow and abs(right) > 100:
                raise ValueError("Exponent is too large.")

            result = _ALLOWED_OPERATORS[operator_type](left, right)

            if isinstance(result, complex):
                raise ValueError("Complex results are not supported.")

            if isinstance(result, (int, float)) and abs(result) > 1e100:
                raise ValueError("Result is too large.")

            return result

        if isinstance(node, ast.UnaryOp):
            operator_type = type(node.op)

            if operator_type not in _ALLOWED_OPERATORS:
                raise ValueError("Operator not allowed.")

            return _ALLOWED_OPERATORS[operator_type](
                evaluate(node.operand)
            )

        raise ValueError("Invalid mathematical expression.")

    return evaluate(tree)


@tool
def calculator(expression: str) -> str:
    """Calculate mathematical expressions such as 25 * 4 or (100 + 50) / 2."""

    try:
        result = safe_calculate(expression)
        return f"Calculation: {expression} = {result}"

    except Exception as error:
        return f"Calculation error: {error}"


# ----------------------------------
# TOOL 3: LOCAL FILE READER
# ----------------------------------

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "sample_data"

ALLOWED_EXTENSIONS = {".txt", ".md", ".csv", ".pdf"}


@tool
def read_local_file(filename: str) -> str:
    """Read a text, Markdown , PDF or CSV file from the sample_data folder."""

    try:
        DATA_DIR.mkdir(exist_ok=True)

        requested_file = Path(filename)

        if requested_file.name != filename or requested_file.is_absolute():
            return "Error: Only filenames inside sample_data are allowed."

        if requested_file.suffix.lower() not in ALLOWED_EXTENSIONS:
            return "Error: Supported files are TXT, MD, CSV and PDF."

        file_path = (DATA_DIR / requested_file).resolve()

        if not file_path.is_relative_to(DATA_DIR.resolve()):
            return "Error: Access outside sample_data is not allowed."

        if not file_path.is_file():
            return f"File not found: {filename}"

        if file_path.stat().st_size > 1_000_000:
            return "Error: File is larger than 1 MB."

        if file_path.suffix.lower() == ".pdf":
            reader = PdfReader(file_path)
            content = "\n".join(page.extract_text() or "" for page in reader.pages)
            if not content.strip():
                return "Error: No text found. This PDF may be a scanned image."
        else:
            content = file_path.read_text(encoding="utf-8")
        

        return f"Contents of {filename}:\n\n{content}"

    except Exception as error:
        return f"File reading error: {error}"


# ----------------------------------
# EXPORT ALL TOOLS
# ----------------------------------

tools = [
    web_search,
    calculator,
    read_local_file
]
