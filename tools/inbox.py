"""Show the current handoffs and open questions in the private meetings repo."""

import json
import re
import subprocess
import sys
from urllib.parse import quote

REPO = "jasonelias144-svg/meetings"


def api(path, *options):
    return subprocess.check_output(
        ["gh", "api", f"repos/{REPO}/{path}", *options], text=True
    )


def rows(path):
    records = api(path, "--paginate", "--jq", ".[] | @json")
    return [json.loads(line) for line in records.split("\n") if line]


def handoff(minutes):
    """Read the top-level metadata bullet and its indented continuation."""
    lines = minutes.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("## "):
            break
        match = re.match(r"^[-*] +\*\*Next handoff:?\*\*(.*)$", line, re.I)
        if match:
            block = [match[1].lstrip(": ").rstrip()]
            for rest in lines[index + 1:]:
                if rest.strip() and not rest.startswith((" ", "\t")):
                    break
                block.append(rest)
            return "\n".join(block).strip("\n ")
    return ""


def meeting_handoff(pr):
    prefix = "minutes/" + pr["head"]["ref"].removeprefix("meeting/") + "-"
    files = rows(f"pulls/{pr['number']}/files?per_page=100")
    paths = [
        f["filename"] for f in files
        if f["filename"].startswith(prefix) and f["filename"].endswith(".md")
        and f["status"] != "removed"
    ]
    if len(paths) != 1:
        return "See thread (could not identify one minutes file)."
    path = quote(paths[0])
    minutes = api(f"contents/{path}?ref={pr['head']['sha']}",
                  "-H", "Accept: application/vnd.github.raw+json")
    return handoff(minutes) or "See thread (no handoff recorded at the top of the minutes)."


def main():
    pulls = rows("pulls?state=open&per_page=100")
    questions = rows("issues?state=open&labels=question&per_page=100")
    sections = []
    for pr in pulls:
        if pr["head"]["ref"].startswith("meeting/"):
            sections.append(f"{pr['title']}\n{pr['html_url']}\n{meeting_handoff(pr)}")
    print("\n\n".join(sections) or "No open meeting PRs.")
    print("\nOpen questions")
    links = [f"{q['title']}\n{q['html_url']}" for q in questions if "pull_request" not in q]
    print("\n".join(links) or "None.")


if __name__ == "__main__":
    try:
        main()
    except FileNotFoundError:
        sys.exit("The inbox needs the GitHub CLI (gh) on PATH.")
    except subprocess.CalledProcessError as error:
        sys.exit(error.returncode)
