"""
Check the pictures before they are committed.

The daily job commits whatever build.py draws, so this stops anything that would
look broken to a visitor but not in a diff:

  * malformed XML                     GitHub shows a broken image
  * an id used twice, or url(#x) with no x   shapes vanish or turn black
  * a class with no rule              it silently never moves
  * scripts, fonts or links to other sites   GitHub blocks them
  * not a number in a path            shapes collapse
  * a picture the README uses but is missing, or one nobody uses

    python scripts/verify.py
"""
import collections
import os
import re
import sys
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def check(path):
    with open(path, encoding="utf-8") as f:
        src = f.read()
    try:
        xml.dom.minidom.parseString(src.encode("utf-8"))
    except Exception as e:
        return ["invalid XML: %s" % e]
    found = []
    ids = re.findall(r'\sid="([^"]+)"', src)
    found += ["id %r used twice" % k for k, v in collections.Counter(ids).items() if v > 1]
    found += ["url(#%s) points at nothing" % k for k in set(re.findall(r"url\(#([^)]+)\)", src)) - set(ids)]
    styles = " ".join(re.findall(r"<style>(.*?)</style>", src, re.S))
    used = {c for names in re.findall(r'class="([^"]+)"', src) for c in names.split()}
    found += ["class %r has no rule" % c for c in sorted(used) if not re.search(r"\.%s\b" % re.escape(c), styles)]
    found += ["animation %r has no keyframes" % k for k in
              set(re.findall(r"animation:([\w-]+) ", styles)) - set(re.findall(r"@keyframes ([\w-]+)", styles))]
    if re.search(r"<(script|image|foreignObject)\b|@import|@font-face", src) or re.search(r'(href|src)="', src):
        found.append("loads something GitHub will block")
    if re.search(r"\b(nan|inf|None)\b", re.sub(r'aria-label="[^"]*"', "", src)):
        found.append("has a value that isn't a number")
    if not re.search(r'viewBox="0 0 \d+ \d+"', src):
        found.append("has no viewBox, so it can't scale")
    if not re.search(r'aria-label="[^"]+"', src):
        found.append("has no description")
    return found


def main():
    with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
        wanted = set(re.findall(r'src="assets/([^"?]+)', f.read()))
    have = {f for f in os.listdir(os.path.join(ROOT, "assets")) if f.endswith(".svg")}
    problems = ["%s is in the README but missing" % f for f in sorted(wanted - have)]
    problems += ["%s is not used by the README" % f for f in sorted(have - wanted)]
    for name in sorted(have):
        problems += ["%s: %s" % (name, p) for p in check(os.path.join(ROOT, "assets", name))]
    if problems:
        print("FAILED\n  " + "\n  ".join(problems))
        return 1
    print("all %d pictures OK" % len(have))
    return 0


if __name__ == "__main__":
    sys.exit(main())
