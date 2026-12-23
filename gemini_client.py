from google import genai
from google.genai import types
from config import GEMINI_API_KEY
MODEL_ID = "gemini-3.5-flash-lite"
ASSISTANT_NAME = "Alphen"
client = genai.Client(api_key = GEMINI_API_KEY)
MAX_HISTORY_TURNS = 5
SYSTEM_INSTRUCTION = f"""
You are {ASSISTANT_NAME}, a friendly and helpful AI assistant.

Follow these rules:
1. Give clear and accurate answers.
2. Explain technical concepts simply.
3. Use examples whenever useful.
4. Keep responses concise unless more detail is requested.
5. If you don't know something, admit it.
"""


def chat():
    conversation_history = []
    print("Chatlit is ready!")
    print("Type 'exit' to quit.")
    print("Type 'reset' to clear conversation.\n")

    try:
        while True:
            user_message = input("You: ").strip()
            if user_message.lower() == "exit":
                print("Chatlit: Goodbye!")
                break
            if user_message.lower() == "reset":
                conversation_history.clear()
                print("Chat history cleared!\n")
                continue
            if not user_message:
                continue

            conversation_history.append(
               types.Content(
                role="user",
                parts=[
                    types.Part.from_text(text=user_message)
                ]
               )
            )
            print("\nChatlit: ", end="", flush=True)
            answer_parts = []

            try:
                stream = client.models.generate_content_stream(
                   model=  MODEL_ID,
                   contents = conversation_history,
                   config= types.GenerateContentConfig(
                    system_instruction=SYSTEM_INSTRUCTION
                   ),
                )

                for chunk in stream:
                    if chunk.text:
                        print(chunk.text, end="", flush=True)
                        answer_parts.append(chunk.text)

                print("\n")

                answer = "".join(answer_parts)

                if not answer:
                    raise RuntimeError("Gemini returned an empty response.")

                conversation_history.append(
                    types.Content(
                        role="model",
                        parts=[
                            types.Part.from_text(text=answer)
                        ]
                    )
                )
                max_messages = MAX_HISTORY_TURNS * 2

                if len(conversation_history) > MAX_HISTORY_TURNS:
                    conversation_history = conversation_history[-max_messages:]

            except Exception as error:
                conversation_history.pop()
                print(f"Chatlit Error: {error}\n")

    except KeyboardInterrupt:
        print("\nChatlit: Chat interrupted")        
    finally:
        client.close()

if __name__ == "__main__":
    chat()