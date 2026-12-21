"""Optional, escaped article blocks. Existing [heading, paragraph] pairs stay unchanged."""
from datetime import date
from html import escape
from urllib.parse import urlsplit


def text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty section text")
    return escape(value)


def comparison(table):
    cols, rows = table.get("columns"), table.get("rows")
    if not isinstance(cols, list) or len(cols) < 2 or not isinstance(rows, list) or not rows:
        raise ValueError("Expected two or more columns and at least one row")
    caption = text(table.get("caption"))
    head = "".join(f'<th scope="col">{text(c)}</th>' for c in cols)
    body = []
    for row in rows:
        if not isinstance(row, list) or len(row) != len(cols):
            raise ValueError("Table row width differs from headers")
        cells = "".join(f"<td>{text(c)}</td>" for c in row[1:])
        body.append(f'<tr><th scope="row">{text(row[0])}</th>{cells}</tr>')
    return (f'<div class="comparison" tabindex="0" role="region" aria-label="{caption}">'
            f'<table><caption>{caption}</caption><thead><tr>{head}</tr></thead>'
            f'<tbody>{"".join(body)}</tbody></table></div>')


def render(block):
    if isinstance(block, list) and len(block) == 2:
        return f'<h2>{escape(block[0])}</h2><p>{escape(block[1])}</p>'
    if not isinstance(block, dict):
        raise ValueError("Expected a section pair or object")
    html = f'<h2>{text(block.get("heading"))}</h2><p>{text(block.get("answer"))}</p>'
    if "table" in block:
        if not isinstance(block["table"], dict):
            raise ValueError("Expected a comparison table")
        html += comparison(block["table"])
    if block.get("limit"):
        html += f'<p><strong>Uygunluk sınırı</strong> · {text(block["limit"])}</p>'
    if not isinstance(block.get("sources", []), list):
        raise ValueError("Expected a list of sources")
    for source in block.get("sources", []):
        if not isinstance(source, dict):
            raise ValueError("Expected a source object")
        url = source.get("url", "")
        text(url)
        parsed = urlsplit(url)
        if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
                or any(c.isspace() or ord(c) < 32 for c in url) or "\\" in url):
            raise ValueError("Source requires a valid HTTPS URL")
        html += f'<p><a class="evidence" href="{escape(url)}">{text(source.get("label"))}</a></p>'
    if block.get("checked"):
        iso = date.fromisoformat(text(block["checked"])).isoformat()
        if iso != block["checked"]:
            raise ValueError("Expected YYYY-MM-DD")
        html += f'<p><small>Son doğrulama · <time datetime="{iso}">{iso}</time></small></p>'
    return html


CSS = """
.article .comparison{max-width:100%;overflow:auto;margin:1.5rem 0}
.article table{width:100%;border-collapse:collapse;text-align:left}
.article caption{text-align:left;font-weight:600;padding-bottom:.7rem}
.article th,.article td{padding:.8rem;border-bottom:1px solid currentColor;vertical-align:top}
.article .evidence{text-decoration:underline;text-underline-offset:.2em;overflow-wrap:anywhere}
"""
