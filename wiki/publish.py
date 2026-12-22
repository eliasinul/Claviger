#!/usr/bin/env python3
"""Copy these pages to the GitHub Wiki tab. Edit the pages here, then run: python3 wiki/publish.py

GitHub creates the wiki's own git repo only after a first page is saved in the browser.
With a folder as argument, the pages are written there and nothing is pushed.
"""

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = "https://github.com/eliasinul/Claviger"
SIDEBAR = """**[el_claviger](Home)**

**Start here**
1. [Install](Install)
2. [Save your keys](Save-your-keys)
3. [Use your keys](Use-your-keys)
4. [Back up and restore](Back-up-and-restore)

**More**
- [Example project](Example-project)
- [GitHub Codespaces](Codespaces)
- [Commands](Commands)
- [If something goes wrong](Troubleshooting)
- [Add your own data sources](Add-a-service)
- [Similar tools](Similar-tools)
- [Guide to every service]({repo}/blob/main/GUIDE.md)
"""


def convert(text: str, home: bool) -> str:
    text = re.sub(r"\]\(\.\./([^)]+)\)", rf"]({REPO}/blob/main/\1)", text)
    text = re.sub(r"\]\(README\.md(#[^)]*)?\)", r"](Home\1)", text)
    text = re.sub(r"\]\(([\w-]+)\.md(#[^)]*)?\)", r"](\1\2)", text)
    # The wiki shows the file name as the title, so a second one is not needed.
    return text if home else re.sub(r"\A# .*\n+", "", text)


def build(out: Path) -> None:
    for page in sorted(HERE.glob("*.md")):
        home = page.name == "README.md"
        (out / ("Home.md" if home else page.name)).write_text(convert(page.read_text(encoding="utf-8"), home), encoding="utf-8")
    (out / "_Sidebar.md").write_text(SIDEBAR.format(repo=REPO), encoding="utf-8")
    shutil.copytree(HERE / "images", out / "images", dirs_exist_ok=True)


def main() -> None:
    if len(sys.argv) > 1:
        out = Path(sys.argv[1])
        out.mkdir(parents=True, exist_ok=True)
        build(out)
        return
    with tempfile.TemporaryDirectory() as tmp:
        if subprocess.run(["git", "clone", "-q", f"{REPO}.wiki.git", tmp], check=False).returncode:
            sys.exit(f"The wiki has no pages yet, or git cannot log in. Save a first page at {REPO}/wiki, then try again.")
        build(Path(tmp))
        subprocess.run(["git", "-C", tmp, "add", "-A"], check=True)
        if subprocess.run(["git", "-C", tmp, "diff", "--cached", "--quiet"], check=False).returncode == 0:
            print("The wiki is already up to date.")
            return
        for key in ("user.name", "user.email"):
            value = subprocess.run(["git", "-C", str(HERE), "config", key], capture_output=True, text=True, check=True).stdout.strip()
            subprocess.run(["git", "-C", tmp, "config", key, value], check=True)
        subprocess.run(["git", "-C", tmp, "commit", "-q", "-m", "Update from the wiki folder"], check=True)
        subprocess.run(["git", "-C", tmp, "push", "-q"], check=True)
    print(f"Published: {REPO}/wiki")


if __name__ == "__main__":
    main()
