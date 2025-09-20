from fastapi import APIRouter
from utils.helpers import load_json
from core.personalization import route_user

router = APIRouter()
USERS_FILE = "data/users.json"

@router.get("/route")
def personalization_route(user_id: str):
    users = load_json(USERS_FILE)
    if user_id not in users:
        return {"error": "User not found"}

    user_profile = users[user_id]
    # Get last mood (from moods.json ideally)
    from utils.helpers import load_json
    moods = load_json("data/moods.json")
    last_mood_tag = moods.get(user_id, [{}])[-1].get("mood_tag", "neutral")

    routing = route_user(last_mood_tag, user_profile)
    return routing