import re

def evaluate_rpn(tokens):
    if not isinstance(tokens, (list, tuple)) or len(tokens) > 10000:
        raise ValueError("Expected a bounded token list")
    stack = []
    for token in tokens:
        if not isinstance(token, str):
            raise ValueError("Tokens must be strings")
        if re.fullmatch(r"[+-]?[0-9]{1,100}", token):
            stack.append(int(token))
            continue
        if token not in {"+", "-", "*", "//"} or len(stack) < 2:
            raise ValueError("Invalid operator or missing operands")
        right, left = stack.pop(), stack.pop()
        if token == "//" and right == 0:
            raise ValueError("Division by zero")
        value = left + right if token == "+" else left - right if token == "-" else left * right if token == "*" else left // right
        if value.bit_length() > 4096:
            raise ValueError("Intermediate result exceeds 4096 bits")
        stack.append(value)
    if len(stack) != 1:
        raise ValueError("Expression must yield exactly one result")
    return stack[0]
