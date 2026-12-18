import httpx

GITHUB_HEADERS = {"Accept": "application/vnd.github+json"}


def repo_info(owner: str, name: str) -> dict:
    response = httpx.get(f"https://api.github.com/repos/{owner}/{name}", headers=GITHUB_HEADERS, timeout=10)
    response.raise_for_status()
    return response.json()


def latest_release(owner: str, name: str) -> dict | None:
    response = httpx.get(f"https://api.github.com/repos/{owner}/{name}/releases/latest", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()
