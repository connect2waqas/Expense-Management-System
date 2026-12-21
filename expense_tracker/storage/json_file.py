import json
import os
import tempfile

from pathlib import Path


def initialize_json_file(file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with file_path.open("x", encoding="utf-8") as file:
            file.write("[]")
    except FileExistsError:
        pass

def read_json_file(file_path: Path) -> list:
    initialize_json_file(file_path)
    with file_path.open("r",encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data,list):
        raise ValueError("json file must contain a list.")
    return data

def write_json_file(file_path: Path, data: list) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)

    temp_path = None

    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            dir=file_path.parent,
            delete=False
        ) as temp_file:

            temp_path = Path(temp_file.name)

            json.dump(data, temp_file, indent=4)

            temp_file.flush()

        os.replace(temp_path, file_path)

    finally:
        if temp_path is not None and temp_path.exists():
            temp_path.unlink()