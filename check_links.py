"""Opens every link of the list and looks for the ones that no longer exist: python check_links.py"""

import re
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

AGENT = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0 Safari/537.36"


def problem_of(link):
    """None if the page exists. Sites that do not answer to programs cannot be checked, and are not a problem."""
    request = urllib.request.Request(link, headers={"User-Agent": AGENT, "Accept": "text/html,*/*", "Accept-Language": "en"})
    for attempt in range(2):
        try:
            with urllib.request.urlopen(request, timeout=40):
                return None
        except urllib.error.HTTPError as problem:
            if problem.code in (404, 410):
                return f"{problem.code}"
            return None
        except Exception as problem:
            reason = f"{type(problem).__name__}: {problem}"
    return reason


def main():
    source = Path(__file__).with_name("README.md").read_text(encoding="utf-8")
    links = list(dict.fromkeys(re.findall(r"\]\((https?://[^)\s]+)\)", source)))
    anchors = {re.sub(r"[^\w\- ]", "", title.lower()).strip().replace(" ", "-") for title in re.findall(r"^#+ (.+)$", source, re.M)}
    problems = [f"#{name}: no such section" for name in re.findall(r"\]\(#([^)]+)\)", source) if name not in anchors]
    with ThreadPoolExecutor(8) as workers:
        problems += [f"{link}: {problem}" for link, problem in zip(links, workers.map(problem_of, links)) if problem]
    print("\n".join(problems) or f"{len(links)} links, all of them work")
    sys.exit(bool(problems))


if __name__ == "__main__":
    main()
