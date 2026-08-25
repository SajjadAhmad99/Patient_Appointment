import json
import os
from typing import Optional


class CheckpointManager:

    def __init__(
        self,
        file_path: str = "checkpoint.json"
    ):
        self.file_path = file_path

    def save(self, state: dict):

        with open(
            self.file_path,
            "w",
            encoding="utf-8"
        ) as file:

            json.dump(
                state,
                file,
                indent=4,
                ensure_ascii=False
            )

    def load(self) -> Optional[dict]:

        if not os.path.exists(self.file_path):
            return None

        with open(
            self.file_path,
            "r",
            encoding="utf-8"
        ) as file:

            return json.load(file)

    def clear(self):

        if os.path.exists(self.file_path):
            os.remove(self.file_path)