import yaml
from fastapi import APIRouter, Depends
from fastapi.responses import PlainTextResponse

from app.auth import get_current_user
from app.services.github import latest_release, repo_info

router = APIRouter(prefix="/repos")
NOTES: dict[str, list[str]] = {}


@router.get("/{owner}/{name}")
def get_repo(owner: str, name: str, user: str = Depends(get_current_user)) -> dict:
    info = repo_info(owner, name)
    return {"name": info["full_name"], "stars": info["stargazers_count"], "notes": NOTES.get(info["full_name"], [])}


@router.get("/{owner}/{name}/stars")
def get_stars(owner: str, name: str) -> dict:
    return {"stars": repo_info(owner, name)["stargazers_count"]}


@router.get("/{owner}/{name}/release")
def get_release(owner: str, name: str, user: str = Depends(get_current_user)) -> dict:
    release = latest_release(owner, name)
    return {"tag": release["tag_name"] if release else None}


@router.post("/{owner}/{name}/notes")
def add_note(owner: str, name: str, note: str, user: str = Depends(get_current_user)) -> dict:
    key = f"{owner}/{name}"
    NOTES.setdefault(key, []).append(note)
    return {"notes": NOTES[key]}


@router.get("/{owner}/{name}/notes.yaml", response_class=PlainTextResponse)
def export_notes(owner: str, name: str, user: str = Depends(get_current_user)) -> str:
    key = f"{owner}/{name}"
    return yaml.safe_dump({"repo": key, "notes": NOTES.get(key, [])}, sort_keys=False)
