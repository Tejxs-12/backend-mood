from fastapi import APIRouter
from core.models import MoodCheck
from core.mood_analyzer import analyze_mood
from utils.helpers import load_json, save_json

router = APIRouter()
MOODS_FILE = "data/moods.json"

@router.post("/mood-check")
def mood_check(mood: MoodCheck):
    mood_tag, confidence = analyze_mood(mood.mood_text)
    mood.mood_tag = mood_tag
    mood.confidence = confidence

    moods = load_json(MOODS_FILE)
    if mood.user_id not in moods:
        moods[mood.user_id] = []
    moods[mood.user_id].append(mood.dict())
    save_json(MOODS_FILE, moods)

    return {"mood_tag": mood_tag, "confidence": confidence}