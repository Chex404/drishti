LABELS = {
    "en": {
        "person": "person",
        "chair": "chair",
        "car": "car",
        "left": "on the left",
        "right": "on the right",
        "ahead": "ahead"
    },
    "hi": {
        "person": "व्यक्ति",
        "chair": "कुर्सी",
        "car": "कार",
        "left": "बाईं ओर",
        "right": "दाईं ओर",
        "ahead": "सामने"
    }
}

def get_label(name, lang="en"):
    return LABELS[lang].get(name, name)

def build_sentence(label, direction, distance, lang="en"):
    dir_text = LABELS[lang][direction]
    return f"{label} {dir_text}, {distance}"

