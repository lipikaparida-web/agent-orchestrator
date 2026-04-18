import ast
import operator


# 🔒 Safe operators only
SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}


# 🔒 Safe calculator (NO eval)
def safe_eval(node):
    if isinstance(node, ast.Num):  # numbers
        return node.n

    elif isinstance(node, ast.BinOp):  # operations like 2+3
        left = safe_eval(node.left)
        right = safe_eval(node.right)
        op = SAFE_OPERATORS.get(type(node.op))

        if op is None:
            raise ValueError("Unsupported operation")

        return op(left, right)

    elif isinstance(node, ast.UnaryOp):  # -3
        operand = safe_eval(node.operand)
        if isinstance(node.op, ast.USub):
            return -operand
        return operand

    else:
        raise ValueError("Invalid expression")


def calculator(expression: str):
    try:
        parsed = ast.parse(expression, mode='eval')
        result = safe_eval(parsed.body)

        return {
            "status": "success",
            "result": result
        }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Invalid expression: {str(e)}"
        }


def weather(city: str):
    try:
        if not city or not isinstance(city, str):
            return {
                "status": "error",
                "message": "Invalid city name"
            }

        city = city.strip().title()

        # Dummy weather response (upgrade later to real API)
        return {
            "status": "success",
            "city": city,
            "temperature": "30°C",
            "condition": "Sunny"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": str(e)
        }