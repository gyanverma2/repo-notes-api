import httpx


def repo_info(owner: str, name: str) -> dict:
    response = httpx.get(f"https://api.github.com/repos/{owner}/{name}", timeout=10)
    response.raise_for_status()
    return response.json()


def latest_release(owner: str, name: str) -> dict | None:
    response = httpx.get(f"https://api.github.com/repos/{owner}/{name}/releases/latest", timeout=10)
    if response.status_code == 404:
        return None
    response.raise_for_status()
    return response.json()
