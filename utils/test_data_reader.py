
import json
import os


def get_test_queries():

    file_path = os.path.join(
        os.path.dirname(os.path.dirname(__file__)),
        "test_data",
        "test_cases.json"
    )

    with open(file_path, "r") as file:

        queries = json.load(file)

    return queries
