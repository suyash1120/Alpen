import os
from google import genai
from google.genai import types

from config import GEMINI_API_KEY

MODEL_ID = os.getenv("GEMINI_MODEL", "gemini-3.5-flash-lite")

client = genai.Client(api_key=GEMINI_API_KEY)


async def stream_generate(contents, system_instruction: str):
    """Send conversation contents to Gemini and yield text chunks as they arrive."""
    config = types.GenerateContentConfig(
        system_instruction=system_instruction,
        temperature=0.2,
        top_p=0.85,
        max_output_tokens=4096,
    )

    stream = await client.aio.models.generate_content_stream(
        model=MODEL_ID,
        contents=contents,
        config=config,
    )

    async for chunk in stream:
        if chunk.text:
            yield chunk.text
