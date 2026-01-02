LABELS = {
    "en": {
        "person": "person",
        "car": "car",
        "left": "on the left",
        "center": "ahead",
        "right": "on the right"
    },
    "hi": {
        "person": "व्यक्ति",
        "car": "कार",
        "left": "बाईं ओर",
        "center": "सामने",
        "right": "दाईं ओर"
    }
}

def get_label(name, lang="en"):
    return LABELS[lang].get(name, name)

def build_sentence(label, direction, lang="en"):
    if lang == "hi":
        return f"{label} {LABELS[lang][direction]}"
    else:
        return f"{label} is {LABELS[lang][direction]}"
