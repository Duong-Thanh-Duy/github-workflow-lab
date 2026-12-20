import re
from exercises._contracts import text

def expression_tokens(value):
    text(value)
    if len(value) > 10000:
        raise ValueError("Expression exceeds length limit")
    tokens = []
    for matched in re.finditer(r"[0-9]+|[+\-*/()]|\s+|.", value, flags=re.DOTALL):
        token = matched.group()
        if token.isspace():
            continue
        if re.fullmatch(r"[0-9]+", token):
            if len(token) > 100:
                raise ValueError("Numeric token exceeds digit limit")
        elif token not in "+-*/()":
            raise ValueError("Unknown expression character")
        tokens.append(token)
    return tokens
