import json
from typing import Any

from fastapi import Request


# Parse three values: filter, range, sort
def parse_query_params(request: Request) -> tuple[dict[str, Any], list[int], list[str]]:
    filter: dict[str, str] = {}  # type: ignore
    range: list[int] = [0, 100]  # type: ignore
    sort: list[str] = ["id", "ASC"]  # type: ignore

    query_params = request.query_params.items()
    print(query_params)
    for param in query_params:
        print(param[0])
        print(param[1])
        if param[0] == "filter":
            filter = json.loads(param[1])
        elif param[0] == "range":
            range = json.loads(param[1])
        elif param[0] == "sort":
            sort = json.loads(param[1])
    return (filter, range, sort)
