def route_user(mood_tag: str, user_profile: dict):
    """
    Simple routing logic for hackathon
    """
    route = "JOURNALING"
    reason = "Neutral or happy mood"

    if mood_tag in ["stressed", "anxious"]:
        route = "ASMR_VOICE"
        reason = f"Detected {mood_tag} mood, prefers {user_profile.get('comfort_style')}"
    elif mood_tag == "sad":
        route = "POSTER_GEN"
        reason = "Detected sad mood"

    return {"route_to": route, "reason": reason}