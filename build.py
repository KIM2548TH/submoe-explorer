"""Puts src/data.json into src/page.html and writes index.html, one file with no other parts. Run: python3 build.py"""
from pathlib import Path
here = Path(__file__).parent
page = (here / "src/page.html").read_text()
assert page.count("/*DATA*/") == 1
(here / "index.html").write_text(page.replace("/*DATA*/", (here / "src/data.json").read_text()))
