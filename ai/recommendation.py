from collections import Counter

def recommend_room(history):

    if len(history) == 0:
        return "Standard"

    result = Counter(history)

    return result.most_common(1)[0][0]