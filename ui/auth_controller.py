
from nicegui import ui

from auth import sign_up, sign_in


def create_auth_handlers(supabase, storage):

    def handle_login(email, password):
        if not email or not password:
            ui.notify(
                'Please enter your email and password.',
                type='warning'
            )
            return

        try:
            sign_in(supabase, email.strip(), password, storage)

            ui.notify('Welcome back to Alpen!', type='positive')
            ui.navigate.reload()

        except Exception as error:
            ui.notify(f'Login failed: {error}', type='negative')

    def handle_signup(email, password, confirm_password):
        if not email or not password or not confirm_password:
            ui.notify('Please fill in all fields.', type='warning')
            return

        if password != confirm_password:
            ui.notify('Passwords do not match.', type='warning')
            return

        if len(password) < 8:
            ui.notify(
                'Password must be at least 8 characters.',
                type='warning'
            )
            return

        try:
            response = sign_up(
                supabase,
                email.strip(),
                password,
                storage
            )

            if response.session:
                ui.notify(
                    'Account created! Welcome to Alpen.',
                    type='positive'
                )
                ui.navigate.reload()
            else:
                ui.notify(
                    'Account created! Please check your email '
                    'to confirm your account, then log in.',
                    type='positive',
                    timeout=7000
                )

        except Exception as error:
            ui.notify(f'Signup failed: {error}', type='negative')

    return handle_login, handle_signup
