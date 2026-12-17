#!/usr/bin/env python3
"""Genera manual.md a partir de index.html. Uso: python3 build-md.py [--check]"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).parent
SKIP = {"style", "svg", "nav", "script", "title", "footer"}
BLOCK = {"p", "div", "small", "summary", "aside", "footer", "caption", "section", "article", "header", "main", "details"}
ITEM_CLASSES = {"btn", "pill", "thanks", "chip"}


class Converter(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.line = [], ""
        self.skip = 0
        self.stack = []  # (tag, closing text)
        self.rows = self.row = None

    def flush(self):
        text = re.sub(r"\s+", " ", self.line).strip()
        text = re.sub(r"\*\*\s*\*\*", "", text)
        if text:
            self.out.append(text)
        self.line = ""

    def handle_starttag(self, tag, attrs):
        if self.skip or tag in SKIP:
            self.skip += tag in SKIP or tag == "svg"
            return
        classes = set((dict(attrs).get("class") or "").split())
        end = ""
        if tag in ("h1", "h2", "h3"):
            self.flush()
            self.line = "#" * int(tag[1]) + " "
        elif tag == "table":
            self.flush()
            self.rows = []
        elif tag == "tr":
            self.row = []
        elif tag in ("td", "th") and self.row is not None:
            self.flush()
        elif tag in ("span", "div") and classes & ITEM_CLASSES:
            self.flush()
            self.line = "- "
            end = "\n"
        elif tag == "span" and "num" in classes:
            end = " "
        elif tag == "span":
            self.line += " "
        elif tag in ("strong", "b"):
            self.line += " **"
            end = "** "
        elif tag == "a" and not (dict(attrs).get("href") or "#").startswith("#"):
            self.line += " ["
            end = "](" + dict(attrs)["href"] + ") "
        elif tag == "br":
            self.line += " · "
            return
        elif tag in BLOCK:
            self.flush()
            end = "\n"
        self.stack.append((tag, end))

    def handle_endtag(self, tag):
        if self.skip:
            if tag in SKIP:
                self.skip -= 1
            return
        while self.stack:
            open_tag, end = self.stack.pop()
            if open_tag == tag:
                break
        if tag in ("td", "th") and self.row is not None:
            self.row.append(re.sub(r"\s+", " ", self.line).strip())
            self.line = ""
        elif tag == "tr" and self.rows is not None:
            self.rows.append(self.row)
            self.row = None
        elif tag == "table":
            self.emit_table()
        elif end == "\n" or tag in ("h1", "h2", "h3"):
            if end.startswith("**"):
                self.line += end
            self.flush()
        else:
            self.line += end

    def handle_data(self, data):
        if not self.skip:
            self.line += data

    def emit_table(self):
        rows, self.rows = self.rows, None
        if not rows:
            return
        lines = ["| " + " | ".join(r) + " |" for r in rows]
        lines.insert(1, "|" + " --- |" * len(rows[0]))
        self.out.append("\n".join(lines))


def build():
    conv = Converter()
    conv.feed((ROOT / "index.html").read_text(encoding="utf-8"))
    conv.flush()
    head = "<!-- Generado desde index.html con build-md.py. No editar a mano. -->"
    body = "\n\n".join([head] + conv.out)
    body = re.sub(r"\*\*(\S[^*]*?)\s+\*\*", r"**\1**", body)
    body = re.sub(r"\[\s+", "[", body)
    return re.sub(r"\*\* ([,.;:])", r"**\1", body) + "\n"


if __name__ == "__main__":
    md, target = build(), ROOT / "manual.md"
    if "--check" in sys.argv:
        current = target.read_text(encoding="utf-8") if target.exists() else ""
        sys.exit(0 if current == md else "manual.md no coincide con index.html: corré python3 build-md.py")
    target.write_text(md, encoding="utf-8")
