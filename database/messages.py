
def save_message(supabase_client, conversation_id, role, content):
    if role not in ("user", "assistant"):
        raise ValueError("Invalid message role.")

    response = (
        supabase_client.table("messages")
        .insert({
            "conversation_id": str(conversation_id),
            "role": role,
            "content": content
        })
        .select("*")
        .execute()
    )

    if not response.data:
        raise RuntimeError("Failed to save message.")

    return response.data[0]


def get_conversation_messages(supabase_client, conversation_id):
    response = (
        supabase_client.table("messages")
        .select("id, role, content, created_at")
        .eq("conversation_id", str(conversation_id))
        .order("created_at", desc=False)
        .execute()
    )

    return response.data or []
