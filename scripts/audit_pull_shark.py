"""Read merged PR totals through an existing GitHub CLI login."""

import argparse
import json
import re
import subprocess
import sys

TIERS = (2, 16, 128, 1024)


def validate_login(login):
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,37}[A-Za-z0-9])?", login):
        raise ValueError("Invalid GitHub username")
    return login


def summarize(login, count):
    if type(count) is not int or count < 0:
        raise ValueError("GitHub returned an invalid PR count")
    next_target = next((tier for tier in TIERS if tier > count), None)
    return {
        "login": validate_login(login),
        "merged_prs_visible_to_current_login": count,
        "next_pull_shark_target": next_target,
        "remaining": None if next_target is None else next_target - count,
        "warning": "Search count is an estimate of progress, not proof of an awarded badge.",
    }


def audit(login):
    validate_login(login)
    query = "query($q:String!){search(query:$q,type:ISSUE){issueCount}}"
    completed = subprocess.run(
        ["gh", "api", "graphql", "-f", "query=" + query,
         "-f", "q=is:pr is:merged author:" + login],
        capture_output=True, text=True, encoding="utf-8", timeout=30, check=False,
    )
    if completed.returncode:
        raise RuntimeError("GitHub query failed. Check gh auth status and network access.")
    payload = json.loads(completed.stdout)
    if payload.get("errors"):
        raise RuntimeError("GitHub returned GraphQL errors; no count was accepted.")
    return summarize(login, payload["data"]["search"]["issueCount"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("login", type=validate_login)
    arguments = parser.parse_args()
    try:
        print(json.dumps(audit(arguments.login), ensure_ascii=False, indent=2))
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError, RuntimeError) as error:
        print("Audit failed: " + str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
