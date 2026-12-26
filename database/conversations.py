
def create_conversation(supabase_client, user_id, title="New conversation"):
    response = (
        supabase_client.table("conversations")
        .insert({
            "user_id": str(user_id),
            "title": title
        })
        .select("*")
        .execute()
    )

    if not response.data:
        raise RuntimeError("Failed to create conversation.")

    return response.data[0]


def get_user_conversations(supabase_client, user_id):
    response = (
        supabase_client.table("conversations")
        .select("id, title, created_at, updated_at")
        .eq("user_id", str(user_id))
        .order("updated_at", desc=True)
        .execute()
    )

    return response.data or []


def get_conversation(supabase_client, conversation_id, user_id):
    response = (
        supabase_client.table("conversations")
        .select("*")
        .eq("id", str(conversation_id))
        .eq("user_id", str(user_id))
        .maybe_single()
        .execute()
    )

    return response.data


def delete_conversation(supabase_client, conversation_id, user_id):
    response = (
        supabase_client.table("conversations")
        .delete()
        .eq("id", str(conversation_id))
        .eq("user_id", str(user_id))
        .select("id")
        .execute()
    )

    return response.data or []
