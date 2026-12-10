#!/usr/bin/env python3
"""HTML report presentation and legacy Markdown support; standard library only."""
import argparse
import html
from html.parser import HTMLParser
from pathlib import Path
import re

HEADINGS = (
    "Decision and target-model recommendations",
    "Scope, evidence and execution provenance",
    "Workload and route inventory",
    "Source AI contracts",
    "Bedrock feature mapping and API migration",
    "Azure-to-AWS service mapping",
    "Unified architecture and data flows",
    "Deployment implementation and gaps",
    "Validation, readiness and next actions",
)
STYLE = """
:root{color-scheme:light;--ink:#17324d;--muted:#52677c;--line:#dce5ed}
*{box-sizing:border-box}body{margin:0;color:var(--ink);background:#f4f7fa;font:16px/1.65 system-ui,sans-serif}
header,main,nav,footer{max-width:1440px;margin:auto;padding:24px 4vw}
header{padding-top:52px}header p,footer{color:var(--muted)}h1{font-size:clamp(28px,4vw,44px);line-height:1.2}
h2{font-size:24px;line-height:1.35;margin-top:0}h3{font-size:18px}
nav{background:#e8eff5}nav ol{columns:2;margin:0;padding-left:24px}a{color:#075a9c}
a:focus-visible{outline:3px solid #bd7900;outline-offset:3px}
section{background:white;border:1px solid var(--line);border-radius:12px;padding:28px;margin:24px 0;scroll-margin-top:24px}
.table-scroll{overflow-x:auto;margin:20px 0}table{border-collapse:collapse;width:100%;font-size:14px;line-height:1.5}
th,td{text-align:left;vertical-align:top;border:1px solid var(--line);padding:12px;min-width:125px;overflow-wrap:anywhere}
th{background:#244e73;color:white;font-weight:600}tbody tr:nth-child(even){background:#f4f7fa}
code{font-size:.9em;background:#edf2f6;padding:2px 4px;overflow-wrap:anywhere}
figure{margin:24px 0}figure img{display:block;max-width:100%;height:auto}figcaption{color:var(--muted);font-size:14px}
@media(max-width:700px){nav ol{columns:1}section{padding:18px}header,main,nav,footer{padding-left:16px;padding-right:16px}}
@media print{body{background:white;font-size:10pt}header,main,nav,footer{max-width:none;padding:8px}
nav{display:none}section{border:0;padding:0;margin:20px 0;break-inside:auto}h2,h3{break-after:avoid}
.table-scroll{overflow:visible}table{font-size:8pt;table-layout:fixed}th,td{min-width:0;padding:5px}
thead{display:table-header-group}tr{break-inside:avoid}a{color:inherit}}
"""


def require(ok, message):
    if not ok:
        raise ValueError(message)


def is_html(report):
    return bool(re.match(r"\s*(?:<!doctype html|<html)\b", report, re.I))


def report_path(root):
    """Prefer HTML if both are present; never silently fall back from broken HTML."""
    root = Path(root)
    for name in ("assessment.html", "assessment.md"):
        path = root / name
        if path.is_file():
            require(not path.is_symlink(), "Report must not be a symlink")
            return path
    raise ValueError("Missing primary report: assessment.html (or explicitly requested/historical assessment.md)")


class Structure(HTMLParser):
    def __init__(self, report):
        super().__init__(convert_charrefs=True)
        self.lines = [0]
        self.lines.extend(m.end() for m in re.finditer("\n", report))
        self.sections = []
        self.active = None
        self.heading = None

    def source_offset(self):
        line, column = self.getpos()
        return self.lines[line - 1] + column

    def handle_starttag(self, tag, attrs):
        require(tag not in {"script", "iframe", "object", "embed", "form", "base"},
                "Active content is not allowed in a migration report")
        for key, value in attrs:
            require(not key.startswith("on") and key not in {"srcdoc", "http-equiv"},
                    "Active report attribute is not allowed")
            if key in {"href", "src", "action"} and value:
                require(not re.match(r"\s*(?:javascript|vbscript|data):", value, re.I),
                        "Unsafe report URL")
        if tag == "section":
            require(self.active is None, "Nested report sections are not supported")
            self.active = {"start": self.source_offset(), "titles": []}
        if tag == "h2":
            require(self.active is not None and self.heading is None, "Report h2 must belong to a section")
            self.heading = []

    def handle_data(self, data):
        if self.heading is not None:
            self.heading.append(data)

    def handle_endtag(self, tag):
        if tag == "h2":
            require(self.heading is not None and self.active is not None, "Unmatched report h2")
            self.active["titles"].append("".join(self.heading).strip())
            self.heading = None
        if tag == "section":
            require(self.active is not None and self.heading is None, "Unmatched report section")
            self.active["end"] = self.source_offset()
            self.sections.append(self.active)
            self.active = None


def sections(report, headings=HEADINGS, label="report"):
    if not is_html(report):
        starts = []
        for title in headings:
            matches = list(re.finditer(r"^## " + re.escape(title) + r"\s*$", report, re.M))
            require(len(matches) == 1, f"Missing/duplicate {label} section: {title}")
            starts.append(matches[0].start())
        require(starts == sorted(starts), f"{label.capitalize()} sections are out of order")
        return [(start, starts[i + 1] if i + 1 < len(starts) else len(report))
                for i, start in enumerate(starts)]
    parser = Structure(report)
    parser.feed(report)
    parser.close()
    require(parser.active is None and parser.heading is None, "Unclosed report section")
    require([s["titles"] for s in parser.sections] == [[h] for h in headings],
            f"Missing/duplicate {label} section or sections out of order")
    require(re.search(r"</body>\s*</html>\s*$", report, re.I), "HTML report must be a complete document")
    return [(s["start"], s["end"]) for s in parser.sections]


def generated_html(body):
    """Convert only the escaped table/paragraph grammar emitted by our validators.

    This is deliberately not a general Markdown renderer. Values were escaped by
    cell(); unescape/re-escape once so literal markup can never become active.
    """
    def safe(value):
        return "<br>".join(html.escape(html.unescape(v.strip())) for v in value.split("<br>"))
    parts = []
    lines = body.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            require(len(rows) >= 2 and all(c == "---" for c in rows[1]), "Invalid generated table")
            require(all(len(row) == len(rows[0]) for row in rows), "Inconsistent generated table width")
            header = "<tr>" + "".join('<th scope="col">' + safe(c) + "</th>" for c in rows[0]) + "</tr>"
            cells = "\n".join("<tr>" + "".join("<td>" + safe(c) + "</td>" for c in row) + "</tr>" for row in rows[2:])
            parts.append('<div class="table-scroll" role="region" aria-label="Report data table" tabindex="0">'
                         "<table><thead>" + header + "</thead><tbody>\n" + cells + "\n</tbody></table></div>")
            continue
        if line.startswith("### "):
            parts.append("<h3>" + safe(line[4:]) + "</h3>")
        elif line.strip():
            parts.append("<p>" + safe(line) + "</p>")
        i += 1
    return "\n".join(parts)


def insert_blocks(report, blocks, mapping, namespace, headings=HEADINGS):
    for name, body in blocks.items():
        start, end = sections(report, headings)[mapping[name]]
        if is_html(report):
            body = generated_html(body)
        begin, finish = f"<!-- {namespace}:{name}:begin -->", f"<!-- {namespace}:{name}:end -->"
        replacement = begin + "\n" + body + "\n" + finish
        found = list(re.finditer(re.escape(begin) + r".*?" + re.escape(finish), report, re.S))
        require(report.count(begin) <= 1 and report.count(finish) <= 1, "Misplaced/duplicate generated block")
        if found:
            match = found[0]
            require(start <= match.start() < match.end() <= end, "Misplaced/duplicate generated block")
            report = report[:match.start()] + replacement + report[match.end():]
        else:
            require(begin not in report and finish not in report, "Broken generated block markers")
            report = report[:end].rstrip() + "\n\n" + replacement + "\n\n" + report[end:]
    return report


def substantive(report, start, end):
    content = re.sub(r"<!-- (?:report|assessment):.*?:begin -->.*?<!-- (?:report|assessment):.*?:end -->",
                     "", report[start:end], flags=re.S)
    if is_html(report):
        content = re.sub(r"<h[1-6]\b[^>]*>.*?</h[1-6]>", "", content, flags=re.S | re.I)
        content = re.sub(r"<a\b[^>]*>.*?</a>", "", content, flags=re.S | re.I)
        content = re.sub(r"<!--.*?-->|<[^>]+>", "", content, flags=re.S)
        return bool(html.unescape(content).strip())
    content = content.split("\n", 1)[-1].strip()
    return bool(content and not re.fullmatch(r"\[[^\]]+\]\([^)]+\)[.]?", content))


def document(title, narratives=None):
    narratives = narratives or [""] * len(HEADINGS)
    require(len(narratives) == len(HEADINGS), "Supply all nine report sections")
    nav = "\n".join(f'<li><a href="#section-{i}">{html.escape(h)}</a></li>' for i, h in enumerate(HEADINGS, 1))
    body = "\n".join(f'<section id="section-{i}"><h2>{html.escape(h)}</h2>\n{n}\n</section>'
                     for i, (h, n) in enumerate(zip(HEADINGS, narratives), 1))
    return ('<!doctype html>\n<html lang="en">\n<head><meta charset="utf-8">'
            '<meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{html.escape(title)}</title><style>{STYLE}</style></head>\n<body>\n'
            f'<header><p>OpenAI Migration Pathways</p><h1>{html.escape(title)}</h1>'
            '<p>Evidence, decisions, and implementation readiness</p></header>\n'
            f'<nav aria-label="Report sections"><ol>{nav}</ol></nav>\n<main>\n{body}\n</main>\n'
            '<footer>Documentation compatibility does not establish account access or runtime behavior.</footer>\n</body></html>\n')


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Create an HTML report scaffold. Author findings, then render tables with the verifier.")
    parser.add_argument("directory", type=Path)
    parser.add_argument("--title", default="AWS migration assessment")
    args = parser.parse_args()
    args.directory.mkdir(parents=True, exist_ok=True)
    with (args.directory / "assessment.html").open("x", encoding="utf-8") as output:
        output.write(document(args.title))
