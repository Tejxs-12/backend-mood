from fastapi import APIRouter
from core.models import UserProfile
from utils.helpers import load_json, save_json

router = APIRouter()

USERS_FILE = "data/users.json"

@router.post("/onboarding")
def onboarding(user: UserProfile):
    users = load_json(USERS_FILE)
    users[user.user_id] = user.dict()
    save_json(USERS_FILE, users)
    return {"status": "success", "message": "Preferences saved"}