# RubricLab: stats for rated LLM responses

# 1. Data
responses = [
    {"model": "Qwen3", "language": "English", "score": 4},
    {"model": "Qwen3", "language": "Telugu", "score": 3},
    {"model": "Qwen3", "language": "Telugu-English", "score": 2},
    {"model": "Qwen3", "language": "Hindi", "score": 1},
    {"model": "Qwen3", "language": "Telugu", "score": 4},
]


# 2. Functions
def overall_average():
    total = 0
    for r in responses:
        total = total + r["score"]
    return total / len(responses)


def average_for(language):
    total = 0
    count = 0
    for r in responses:
        if r["language"] == language:
            total = total + r["score"]
            count = count + 1
    if count == 0:
        return None
    return total / count


def show_low_scores():
    low_count = 0
    for r in responses:
        if r["score"] <= 2:
            print("Needs review:", r["language"], r["score"])
            low_count = low_count + 1
    print("Low scores:", low_count)


# 3. Results
print("Overall average:", overall_average())
print("Telugu average:", average_for("Telugu"))
print("English average:", average_for("English"))
print("Tamil average:", average_for("Tamil"))
show_low_scores()