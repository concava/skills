"""Report upstream changes without downloading or executing upstream code."""

import json
import os
import subprocess
import sys
from functools import cache
from pathlib import Path

TITLE = "Upstream skill updates"
MARKER = "<!-- concava-updates-v1 -->"


def api(endpoint, *args):
    result = subprocess.run(
        ["gh", "api", endpoint, *args], capture_output=True, text=True, timeout=60
    )
    if result.returncode:
        raise RuntimeError(result.stderr.strip() or "GitHub API request failed")
    return json.loads(result.stdout)


@cache
def tree(repo, ref):
    data = api(f"repos/{repo}/git/trees/{ref}?recursive=1")
    if data["truncated"]:
        raise RuntimeError("GitHub truncated the tree")
    return {entry["path"]: entry["sha"] for entry in data["tree"]}


@cache
def latest(repo):
    return api(f"repos/{repo}/commits/HEAD")["sha"]


def compare(source):
    repo, path, pin = (source[key] for key in ("repo", "path", "commit"))
    head = latest(repo)
    old = tree(repo, pin).get(path)
    new = tree(repo, head).get(path)
    if not old or not new:
        missing = pin if not old else head
        raise RuntimeError(f"Path missing at {missing}")
    url = f"https://github.com/{repo}"
    status = "Current" if old == new else "Changed"
    link = f"[{pin[:8]}…{head[:8]}]({url}/compare/{pin}...{head})"
    return status, f"{link} · [source]({url}/tree/{head}/{path})"


def sync_issue(report, pending):
    endpoint = "repos/" + os.environ["GITHUB_REPOSITORY"] + "/issues"
    pages = api(endpoint + "?state=open&per_page=100",
                "--paginate", "--slurp")
    issue = next((item for page in pages for item in page
                  if item["user"]["login"] == "github-actions[bot]"
                  and (item["body"] or "").startswith(MARKER)), None)
    if not pending and not issue:
        return
    body = MARKER + "\n" + report
    if issue:
        if pending and body == issue["body"]:
            return
        api(f"{endpoint}/{issue['number']}", "-X", "PATCH", "-f", "body=" + body,
            "-f", "state=" + ("open" if pending else "closed"))
    else:
        api(endpoint, "-X", "POST", "-f", "title=" + TITLE, "-f", "body=" + body)


def main():
    sources = json.loads(Path("sources.json").read_text())
    external = {p.parent.name for p in Path("skills").glob("*/SKILL.md")} - {"task"}
    if not sources or {s["skill"] for s in sources} != external:
        sys.exit("sources.json must cover all third-party skills")
    header = ["| Skill | Repository and path | Status | Revisions |", "|---|---|---|---|"]
    rows, pending = [], []
    errors = 0
    for source in sources:
        name, repo, path = (source[key] for key in ("skill", "repo", "path"))
        try:
            status, details = compare(source)
        except (RuntimeError, subprocess.TimeoutExpired) as exc:
            print(f"{repo}/{path}: {exc}", file=sys.stderr)
            errors += 1
            status, details = "Error", "See the Actions log"
        row = f"| {name} | `{repo}/{path}` | {status} | {details} |"
        rows.append(row)
        if status != "Current":
            pending.append(row)
    summary = "\n".join(["## " + TITLE, "", *header, *rows])
    print(summary)
    if "GITHUB_STEP_SUMMARY" in os.environ:
        with open(os.environ["GITHUB_STEP_SUMMARY"], "a") as out:
            print(summary, file=out)
    if "--issue" in sys.argv:
        report = "\n".join(["Review changed paths and preserve local adaptations.",
                            "Compare links include the whole repository.", "", *header,
                            *pending]) if pending else "All tracked paths are current."
        sync_issue(report, pending)
    if errors:
        sys.exit(f"{errors} source checks failed")


if __name__ == "__main__":
    main()
