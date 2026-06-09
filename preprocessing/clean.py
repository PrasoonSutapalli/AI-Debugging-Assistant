import json
from bs4 import BeautifulSoup

INPUT_FILE = "data/stackoverflow_errors.json"
OUTPUT_FILE = "data/cleaned_stackoverflow.json"

with open(INPUT_FILE, "r", encoding="utf-8") as f:
    data = json.load(f)

for item in data:

    if item.get("question"):
        item["question"] = BeautifulSoup(
            item["question"],
            "html.parser"
        ).get_text(separator=" ")

    if item.get("answer"):
        item["answer"] = BeautifulSoup(
            item["answer"],
            "html.parser"
        ).get_text(separator=" ")

with open(
    OUTPUT_FILE,
    "w",
    encoding="utf-8"
) as f:

    json.dump(
        data,
        f,
        ensure_ascii=False,
        indent=4
    )

print(f"Cleaned {len(data)} records")