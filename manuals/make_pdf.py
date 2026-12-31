"""
Makes the PDF of the four documents of this folder, next to each one.

With the environment active, from the main folder of the repository:

    python manuals/make_pdf.py                       # the four documents, in a few seconds
    python manuals/make_pdf.py simulation-manual     # only one of them

Mistune, which comes with JupyterLab, turns the Markdown into a web page, and Chrome or Chromium prints it. The environment
variable CHROME can have the command of the browser, with its options, if it is not in one of the usual places.
"""
import os
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import mistune

HERE = Path(__file__).resolve().parent
DOCUMENTS = ("simulation-manual", "test-results", "revision-2-changes", "optimization-report")
BROWSERS = ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome")
# Size and line height of the text. These are the ones that leave the fewest blank parts at the end of the pages
TEXT = {"simulation-manual": "9.7pt/1.47", "test-results": "9.5pt/1.41", "revision-2-changes": "9.5pt/1.41", "optimization-report": "9.9pt/1.46"}
# How much of the page a figure can take, for the ones that are not as wide as the text
SIZES = {"manual-01-flow": "max-height:205mm"}

STYLE = """
@page { size: A4; margin: 15mm 19mm 16mm; @bottom-center { content: counter(page) " / " counter(pages); font: 8pt sans-serif } }
body { font: TEXT "Noto Sans", "DejaVu Sans", sans-serif; color: #1c2430; margin: 0 }
h1 { font-size: 21pt; line-height: 1.2; margin: 0 0 6pt }
h2 { font-size: 15pt; margin: 20pt 0 7pt; padding-bottom: 3pt; border-bottom: 1px solid #b8c2ce }
h3 { font-size: 11.5pt; margin: 14pt 0 5pt }
p, ul, ol { margin: 0 0 7pt }
ul, ol { padding-left: 16pt }
li { margin-bottom: 3pt }
a { color: #1c5fae; text-decoration: none }
code { font: 0.88em "DejaVu Sans Mono", monospace; background: #f1f4f7; padding: 0 2px }
pre { background: #f1f4f7; padding: 8pt; line-height: 1.4; font-size: 8.6pt; margin: 4pt 0 9pt }
pre code { padding: 0; white-space: pre-wrap }
blockquote { margin: 4pt 0 9pt; padding: 5pt 9pt; background: #f4f7fa; border-left: 3px solid #1757ac; font-size: 9pt }
blockquote p { margin: 0 }
figure { margin: 10pt 0; text-align: center }
img { max-width: 100%; max-height: 150mm }
figcaption { font-size: 8.6pt; color: #46525f; margin-top: 4pt }
table { border-collapse: collapse; width: 100%; margin: 6pt 0 10pt; font-size: 8.8pt; line-height: 1.35 }
th { text-align: left; background: #edf1f5 }
th, td { border-bottom: 1px solid #d5dce4; vertical-align: top; padding: 3.5pt 6pt }
thead { display: table-header-group }
thead:not(:has(th:not(:empty))) { display: none }

/* Where a page can end: not after a heading, nor between a table or a list and the line that introduces it */
p, li { orphans: 2; widows: 2 }
tr, pre, figure, blockquote, table { break-inside: avoid }
table:has(tr:nth-child(13)) { break-inside: auto }
tbody tr:nth-child(-n+3) { break-after: avoid }
tbody tr:not(:has(td:nth-child(n+2):not(:empty))) { break-after: avoid }
td:last-child strong { white-space: nowrap }
h2, h3, blockquote, p.intro, p:not(.free):has(+ table), p:has(+ pre), p:has(+ blockquote), p:has(+ ul), p:has(+ ol) { break-after: avoid }
"""


def anchor(title):
    """The name that GitHub gives to a heading, for the links to it."""
    return re.sub(r"[^\w\- ]", "", re.sub(r"<[^>]+>", "", title).lower()).replace(" ", "-")


def web_page(name):
    """The document as a web page. The links to other files of the repository are left as text, because a PDF is read apart."""
    text = (HERE / f"{name}.md").read_text(encoding="utf-8")
    title = re.match(r"# (.+)", text)[1]
    body = mistune.create_markdown(plugins=["table"], escape=False)(text)
    body = re.sub(r"<(h[123])>(.*?)</\1>", lambda m: f'<{m[1]} id="{anchor(m[2].replace("&amp;", "&"))}">{m[2]}</{m[1]}>', body)
    body = re.sub(r"<p>(<img[^>]*>)</p>\s*<p>(<em>Figure.*?</em>)</p>", r"<figure>\1<figcaption>\2</figcaption></figure>", body, flags=re.S)
    body = re.sub(r"<p>((?:(?!</p>).)*:)</p>(\s*<figure>)", r'<p class="intro">\1</p>\2', body, flags=re.S)
    body = re.sub(r"<p>((?:(?!</p>).)*[.])</p>(\s*<table>)", r'<p class="free">\1</p>\2', body, flags=re.S)
    body = re.sub(r'<a href="(?!http|#)[^"]*">(.*?)</a>', r"\1", body)
    body = re.sub(r'<td style="text-align:right">([^<]{1,14})</td>', r'<td style="text-align:right;white-space:nowrap">\1</td>', body)
    for image, size in SIZES.items():
        body = re.sub(rf'(<img [^>]*{image}[^>]*?)( ?/?>)', rf'\1 style="{size}"\2', body)
    body = re.sub(r'src="(?!\w+:)', f'src="{HERE.as_uri()}/', body)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{title}</title>'
            f'<style>{STYLE.replace("TEXT", TEXT[name])}</style></head><body>{body}</body></html>')


def browser():
    """The command of the browser."""
    if "CHROME" in os.environ:
        return shlex.split(os.environ["CHROME"])
    found = [path for path in map(shutil.which, BROWSERS) if path]
    if not found:
        sys.exit("Chrome or Chromium is needed. If it is installed, its command can go in the environment variable CHROME")
    return found[:1]


def make_pdf(name):
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / f"{name}.html"
        page.write_text(web_page(name), encoding="utf-8")
        subprocess.run([*browser(), "--headless", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        f"--user-data-dir={folder}/profile", f"--print-to-pdf={HERE / name}.pdf", page.as_uri()],
                       check=True, timeout=120, stderr=subprocess.DEVNULL)
    print(f"manuals/{name}.pdf")


if __name__ == "__main__":
    for document in sys.argv[1:] or DOCUMENTS:
        make_pdf(document)
