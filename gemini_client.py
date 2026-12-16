from code import interact
from google import genai
from config import GEMINI_API_KEY
MODEL_ID = "gemini-3.8-flash"

client = genai.Client(api_key = GEMINI_API_KEY)

def chat():
    previous_interaction_id = None

    print("Chatlit is ready! Type 'exit' to quit.")

    try:
        while True:
            user_message = input("You: ").strip()
            if user_message.lower() == "exit":
                print("Chatlit: Goodbye!")
                break
            if not user_message:
                continue
            request ={
                "model": MODEL_ID,
                "input": user_message
            }

            if previous_interaction_id:
                request["previous_interaction_id"] =(
                    previous_interaction_id
                )
            interaction = client.interactions.create(**request)
            print("\nChatlit:", interaction.output_text, "\n")

            previous_interaction_id = interaction.id
    finally:
        client.close()
    
if __name__ == "__main__":
    chat()