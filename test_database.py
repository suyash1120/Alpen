
from getpass import getpass

from supabase_client import create_supabase_client

from database.conversations import (
    create_conversation,
    delete_conversation,
)

from database.messages import (
    save_message,
    get_conversation_messages,
)


def main():
    supabase_client = create_supabase_client()
    conversation = None

    email = input("Supabase email: ").strip()
    password = getpass("Supabase password: ")

    try:
        # Authenticate using your existing account.
        response = supabase_client.auth.sign_in_with_password({
            "email": email,
            "password": password
        })

        user_id = response.user.id
        print("\n1. Authentication successful!")

        # Create a test conversation.
        conversation = create_conversation(
            supabase_client,
            user_id,
            "Alpen Database Test"
        )

        conversation_id = conversation["id"]
        print("2. Conversation created!")

        # Save test messages.
        save_message(
            supabase_client,
            conversation_id,
            "user",
            "Hello Alpen!"
        )

        save_message(
            supabase_client,
            conversation_id,
            "assistant",
            "Hello! Database test successful."
        )

        print("3. Messages saved!")

        # Retrieve messages.
        messages = get_conversation_messages(
            supabase_client,
            conversation_id
        )

        assert len(messages) == 2
        assert messages[0]["content"] == "Hello Alpen!"
        assert messages[1]["content"] == "Hello! Database test successful."

        print("4. Messages retrieved and verified!")

        print("\nDatabase test passed! 🎉")

    finally:
        # Remove the temporary conversation and its messages.
        if conversation:
            try:
                delete_conversation(
                    supabase_client,
                    conversation["id"],
                    user_id
                )
                print("5. Test conversation cleaned up!")
            except Exception as error:
                print(f"Cleanup failed: {error}")
                print("Delete the test conversation manually in Supabase.")

        supabase_client.auth.sign_out(
            options={"scope": "local"}
        )


if __name__ == "__main__":
    main()
