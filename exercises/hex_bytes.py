import re
from exercises._contracts import text

def parse_hex_bytes(value):
    text(value)
    if len(value) > 200000 or len(value) % 2 or not re.fullmatch(r"[0-9a-fA-F]*", value):
        raise ValueError("Expected complete hex byte pairs without separators")
    return bytes.fromhex(value)
