import os
from nicegui import app, ui, Client

from ai.conversation import GeminiChat
from config import ALPEN_STORAGE_SECRET
from supabase_client import create_supabase_client
from auth import restore_session, sign_out
from ui.auth_ui import show_auth_screen
from ui.auth_controller import create_auth_handlers
from ui.chat_ui import show_chat_screen

APP_NAME = 'Alpen'


@ui.page('/')
async def main_page(client: Client):
    # Wait until the browser connects.
    await client.connected()

    # Initialize visitor-specific state.
    user_storage = app.storage.user
    supabase_client = create_supabase_client()
    gemini_chat = GeminiChat()

    # Restore previous login.
    current_user = restore_session(
        supabase_client,
        user_storage
    )

    # Prepare authentication callbacks.
    handle_login, handle_signup = create_auth_handlers(
        supabase_client,
        user_storage
    )

    if current_user is None:
        show_auth_screen(
            on_login=handle_login,
            on_signup=handle_signup
        )
        return

    def handle_logout():
        try:
            sign_out(supabase_client, user_storage)
            ui.notify('You have been logged out.', type='positive')
            ui.navigate.reload()
        except Exception as error:
            print(f'Logout error: {error}')
            ui.notify('Could not log out. Please try again.', type='negative')

    show_chat_screen(
        app_name=APP_NAME,
        gemini_chat=gemini_chat,
        on_logout=handle_logout
    )


if __name__ in {'__main__', '__mp_main__'}:
    ui.run(
        title=APP_NAME,
        favicon='🏔️',
        host='0.0.0.0',
        port=int(os.environ.get('PORT', 8080)),
        storage_secret=ALPEN_STORAGE_SECRET,
    )
