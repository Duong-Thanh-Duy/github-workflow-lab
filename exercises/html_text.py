import html
from exercises._contracts import text

def escape_html_text(value):
    return html.escape(text(value), quote=True)
