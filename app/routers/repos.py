from fastapi import APIRouter, Depends

from app.auth import get_current_user
from app.services.github import latest_release, repo_info

router = APIRouter(prefix="/repos")
NOTES: dict[str, list[str]] = {}


@router.get("/{owner}/{name}")
def get_repo(owner: str, name: str, user: str = Depends(get_current_user)) -> dict:
    info = repo_info(owner, name)
    return {"name": info["full_name"], "notes": NOTES.get(info["full_name"], [])}


@router.get("/{owner}/{name}/release")
def get_release(owner: str, name: str, user: str = Depends(get_current_user)) -> dict:
    release = latest_release(owner, name)
    return {"tag": release["tag_name"] if release else None}


@router.post("/{owner}/{name}/notes")
def add_note(owner: str, name: str, note: str, user: str = Depends(get_current_user)) -> dict:
    key = f"{owner}/{name}"
    NOTES.setdefault(key, []).append(note)
    return {"notes": NOTES[key]}


@router.delete("/{owner}/{name}/notes")
def clear_notes(owner: str, name: str, user: str = Depends(get_current_user)) -> dict:
    NOTES.pop(f"{owner}/{name}", None)
    return {"notes": []}
