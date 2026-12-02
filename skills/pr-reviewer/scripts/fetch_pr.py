"""Download a public GitHub pull request: its details and its diff. No login needed.
Usage: python fetch_pr.py owner/repo 123
Optional: set GITHUB_TOKEN to raise GitHub's API limit (60 requests an hour without it).
"""
import json, os, sys, time, urllib.request

def get(url, accept="*/*", tries=4):
    headers = {"Accept": accept, "User-Agent": "pr-reviewer-skill"}
    if os.environ.get("GITHUB_TOKEN") and "api.github.com" in url:
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    req = urllib.request.Request(url, headers=headers)
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.read().decode("utf-8")
        except urllib.error.HTTPError as e:
            if e.code < 500 or attempt == tries - 1:
                raise
            time.sleep(2 * (attempt + 1))  # GitHub hiccup: wait, then try again

def details(repo, number):
    """Title and description from the GitHub API."""
    try:
        pr = json.loads(get(f"https://api.github.com/repos/{repo}/pulls/{number}", "application/vnd.github+json"))
        return pr["title"], pr.get("body") or "(none)"
    except urllib.error.HTTPError as e:  # e.g. 403: the API limit for anonymous users
        return "(could not load)", f"(GitHub API said {e.code}. Set GITHUB_TOKEN and try again.)"

def get_diff(repo, number):
    """The diff, from the API first, then from the public .diff link."""
    try:
        return get(f"https://api.github.com/repos/{repo}/pulls/{number}", "application/vnd.github.v3.diff")
    except urllib.error.HTTPError:
        return get(f"https://github.com/{repo}/pull/{number}.diff")

def main(repo, number):
    url = f"https://github.com/{repo}/pull/{number}"
    diff = get_diff(repo, number)
    open("pr.diff", "w").write(diff)
    files = [l.split(" b/")[-1] for l in diff.splitlines() if l.startswith("diff --git")]
    adds = sum(1 for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++"))
    dels = sum(1 for l in diff.splitlines() if l.startswith("-") and not l.startswith("---"))
    title, body = details(repo, number)
    print(f"Title: {title}")
    print(f"URL: {url}")
    print(f"Changed: +{adds} -{dels} in {len(files)} files")
    for f in files:
        print(f"  - {f}")
    print("\nDescription:\n" + body[:1500])
    print(f"\nSaved the diff to pr.diff ({len(diff.splitlines())} lines)")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
