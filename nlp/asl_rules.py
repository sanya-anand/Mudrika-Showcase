# nlp/asl_rules.py

import re

# Words to remove (auxiliary / filler)
STOP_WORDS = {
    "is", "am", "are", "was", "were",
    "the", "a", "an",
    "to", "of", "in", "on",
    "do", "does", "did",
    "please", "can", "could",
    "would", "should"
}

# ASL reorder rules (simple topic-comment)
def asl_reorder(tokens):
    """
    Convert English word order to simple ASL style.
    Example:
    I am going to school -> I SCHOOL GO
    """

    if not tokens:
        return tokens

    # simple rule: move verbs to end
    verbs = {"go", "eat", "drink", "play", "study", "work", "want"}

    topic = []
    action = []

    for word in tokens:
        if word in verbs:
            action.append(word)
        else:
            topic.append(word)

    return topic + action


def remove_stop_words(tokens):
    return [word for word in tokens if word not in STOP_WORDS]


def handle_unknown_words(tokens, known_words, available_letters):
    processed = []

    for word in tokens:
        if word in known_words:
            processed.append(word)
        else:
            # fingerspell the word letter by letter
            for ch in word.lower():
                if ch in available_letters:
                    processed.append(ch)

    return processed