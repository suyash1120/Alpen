from google import genai
from config import GEMINI_API_KEY
MODEL_ID = "gemini-3.5-flash-lite"
ASSISTANT_NAME = "Chatlit"
client = genai.Client(api_key = GEMINI_API_KEY)
MAX_HISTORY_MESSAGES = 10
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

    if len(conversation_history) > MAX_HISTORY_MESSAGES:
        conversation_history = conversation_history[-MAX_HISTORY_MESSAGES:]

    try:
        while True:
            user_message = input("You: ").strip()
            if user_message.lower() == "exit":
                break
            if user_message.lower() == "reset":
                conversation_history.clear()
                print("Chat history cleared!\n")
                continue
            if not user_message:
                continue

            conversation_history.append({
                "type":"user_input",
                "content": [{
                    "type":"text",
                    "text": user_message
                }]
            })

            try:
                interaction = client.interactions.create(
                   model=  MODEL_ID,
                   input = conversation_history,
                   system_instruction=SYSTEM_INSTRUCTION,
                   store=False
                )
                answer = interaction.output_text

                for step in interaction.steps:
                    conversation_history.append(
                        step.model_dump()
                    )

                print(f"\nChatlit: {answer}\n")
            except Exception as error:
                conversation_history.pop()
                print(f"Error: {error}\n")

           

            
    finally:
        client.close()

def stream_response(prompt: str):
        stream = client.models.generate_content_stream(
            model=MODEL_ID,
            contents=prompt,
            config={"system_instruction": SYSTEM_INSTRUCTION},
        )

        print("Chatlit: ", end="", flush=True)

        for chunk in stream:
            if chunk.text:
                print(chunk.text, end ="", flush=True)

        print("\n")
    
if __name__ == "__main__":
    try:
        prompt = input("You: ")
        stream_response(prompt)
    except Exception as error:
        print("Error:", error)
    finally:
        client.close()