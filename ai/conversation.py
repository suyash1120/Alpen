from google.genai import types

from ai.llm import stream_generate
from ai.prompts import SYSTEM_INSTRUCTION

MAX_HISTORY_TURNS = 15


class GeminiChat:
    """Manages multi-turn streaming conversations with Gemini."""

    def __init__(self):
        self.history = []
        self.generation_id = 0

    def reset(self):
        """Clear conversation history and cancel any active stream."""
        self.generation_id += 1
        self.history.clear()

    async def stream_reply(self, user_message: str):
        """Stream a reply for user_message while keeping conversation history."""
        cleaned = (user_message or "").strip()
        if not cleaned:
            raise ValueError("User message cannot be empty.")

        current_generation = self.generation_id

        user_content = types.Content(
            role="user",
            parts=[types.Part.from_text(text=cleaned)],
        )
        contents = self.history + [user_content]
        answer_parts = []

        async for chunk in stream_generate(contents, SYSTEM_INSTRUCTION):
            if current_generation != self.generation_id:
                return
            answer_parts.append(chunk)
            yield chunk

        answer = "".join(answer_parts)
        if not answer.strip():
            raise RuntimeError("Gemini returned an empty response.")

        if current_generation == self.generation_id:
            model_content = types.Content(
                role="model",
                parts=[types.Part.from_text(text=answer)],
            )
            self.history.extend([user_content, model_content])
            self.history = self.history[-(MAX_HISTORY_TURNS * 2):]
