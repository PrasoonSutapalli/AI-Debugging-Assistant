import requests
import json
import time
import os

ERRORS = [
    "ModuleNotFoundError",
    "ImportError",
    "AttributeError",
    "TypeError",
    "KeyError",
    "ValueError",
    "IndexError",
    "NameError",
    "SyntaxError",
    "RuntimeError"
]

BASE_SEARCH_URL = "https://api.stackexchange.com/2.3/search/advanced"
BASE_ANSWER_URL = "https://api.stackexchange.com/2.3/answers"


def get_questions(error_type, pagesize=20):

    params = {
        "site": "stackoverflow",
        "q": error_type,
        "accepted": True,
        "pagesize": pagesize,
        "filter": "withbody"
    }

    try:

        response = requests.get(
            BASE_SEARCH_URL,
            params=params,
            timeout=30
        )

        print(
            f"\n[{error_type}] Status Code:",
            response.status_code
        )

        if response.status_code != 200:

            print(
                f"Error fetching {error_type}"
            )

            print(
                "Response:",
                response.text
            )

            return []

        data = response.json()

        if "error_name" in data:

            print(
                f"API Error: {data['error_name']}"
            )

            print(data)

            return []

        print(
            "Quota Remaining:",
            data.get(
                "quota_remaining",
                "Unknown"
            )
        )

        return data.get("items", [])

    except Exception as e:

        print(
            f"Exception while fetching "
            f"{error_type}: {e}"
        )

        return []


def get_answer(answer_id):

    params = {
        "site": "stackoverflow",
        "filter": "withbody"
    }

    url = f"{BASE_ANSWER_URL}/{answer_id}"

    try:

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        if response.status_code != 200:
            return ""

        data = response.json()

        items = data.get("items", [])

        if not items:
            return ""

        return items[0].get(
            "body",
            ""
        )

    except Exception as e:

        print(
            f"Answer Fetch Error: {e}"
        )

        return ""


def build_dataset():

    dataset = []

    for error in ERRORS:

        print(
            f"\nFetching: {error}"
        )

        questions = get_questions(error)

        print(
            f"Questions Found: "
            f"{len(questions)}"
        )

        for q in questions:

            if "accepted_answer_id" not in q:
                continue

            answer_id = q[
                "accepted_answer_id"
            ]

            answer_body = get_answer(
                answer_id
            )

            record = {
                "error_type": error,
                "title": q.get(
                    "title",
                    ""
                ),
                "question": q.get(
                    "body",
                    ""
                ),
                "answer": answer_body,
                "tags": q.get(
                    "tags",
                    []
                ),
                "score": q.get(
                    "score",
                    0
                ),
                "view_count": q.get(
                    "view_count",
                    0
                ),
                "question_id": q.get(
                    "question_id",
                    ""
                )
            }

            dataset.append(record)

            print(
                "Saved:",
                q.get(
                    "title",
                    ""
                )
            )

            time.sleep(0.5)

        time.sleep(2)

    return dataset


def save_dataset(dataset):

    os.makedirs(
        "data",
        exist_ok=True
    )

    with open(
        "data/stackoverflow_errors.json",
        "w",
        encoding="utf-8"
    ) as f:

        json.dump(
            dataset,
            f,
            ensure_ascii=False,
            indent=4
        )

    print(
        f"\nSaved "
        f"{len(dataset)} records"
    )


if __name__ == "__main__":

    data = build_dataset()

    print(
        f"\nTotal records collected: "
        f"{len(data)}"
    )

    if len(data) > 0:
        print("\nSample Record:")
        print(data[0])

    save_dataset(data)