from pydantic import BaseModel
from typing import Optional

class UserProfile(BaseModel):
    user_id: str
    music_pref: str
    comfort_style: str
    poster_style: str
    fav_quote: Optional[str] = "Keep going, you are doing great!"

class MoodCheck(BaseModel):
    user_id: str
    mood_text: str
    mood_tag: Optional[str] = None
    confidence: Optional[float] = None