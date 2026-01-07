from utils.text_preprocessing import clean_text

ETHICS_KEYWORDS = {
    "Bias": ["gender", "race", "caste", "minority", "discrimination"],
    "Privacy": ["personal", "tracking", "surveillance", "consent"],
    "Transparency": ["blackbox", "unexplainable", "no explanation"],
    "Security": ["unencrypted", "breach", "leak"],
    "Fairness": ["automated decision", "unfair", "no appeal"]
}

def analyze_ethics(text):
    tokens = clean_text(text)
    joined_text = " ".join(tokens)

    results = {}

    for category, keywords in ETHICS_KEYWORDS.items():
        score = 0
        found = []

        for keyword in keywords:
            if keyword in joined_text:
                score += 20
                found.append(keyword)

        if score >= 60:
            level = "High Risk"
        elif score >= 30:
            level = "Medium Risk"
        else:
            level = "Low Risk"

        results[category] = {
            "score": score,
            "level": level,
            "keywords": found
        }

    return results
