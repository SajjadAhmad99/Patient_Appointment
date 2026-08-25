from typing import List, Dict, Any


class ConversationMemory:

    def __init__(self):
        self.messages: List[Dict[str, Any]] = []

    def add_message(
        self,
        user_message: str,
        assistant_response: str
    ):
        self.messages.append(
            {
                "user": user_message,
                "assistant": assistant_response
            }
        )

    def get_history(self):
        return self.messages

    def get_last_messages(self, limit: int = 5):
        return self.messages[-limit:]
    def restore(self, messages):

        self.messages = messages or []

    def clear(self):
        self.messages.clear()