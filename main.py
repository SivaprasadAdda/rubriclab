# RubricLab: stats for rated LLM responses

# 1. Data
import json

try:
    with open("responses.json", "r", encoding = "utf-8") as file:
        responses=json.load(file)
except FileNotFoundError:
    print("Error: the file was not found")
    raise SystemExit(1)
except json.JSONDecodeError as error:
    print("Error: the file is not valid JSON")
    print("check near line", error.lineno)
    raise SystemExit(1)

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

report = {
    "overall": overall_average(),
    "telugu": average_for("Telugu"),
    "english": average_for("English")
}

with open("report.json", "w", encoding="utf-8") as file:
    json.dump(report, file, indent=4)

print("Report saved.")