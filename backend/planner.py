from broll_data import BROLLS

def is_visual_moment(text: str) -> bool:
    keywords = [
        "street food", "khula", "hygiene", "clean",
        "health", "khana", "food"
    ]
    return any(word in text.lower() for word in keywords)


def pick_broll(text: str):
    if "street" in text or "street food" in text:
        return "broll_1"
    if "hygiene" in text or "khula" in text:
        return "broll_3"
    if "clean" in text or "trusted" in text:
        return "broll_4"
    if "health" in text:
        return "broll_6"
    return None


def generate_timeline(transcript):
    insertions = []
    last_insert_time = -10

    for seg in transcript:
        if seg["start"] < 3:
            continue

        if seg["start"] - last_insert_time < 5:
            continue

        if is_visual_moment(seg["text"]):
            broll_id = pick_broll(seg["text"])
            if broll_id:
                insertions.append({
                    "start_sec": round(seg["start"] + 0.5, 2),
                    "duration_sec": 2.5,
                    "broll_id": broll_id,
                    "confidence": 0.75,
                    "reason": f"Visual reinforces: '{seg['text']}'"
                })
                last_insert_time = seg["start"]

    return insertions
