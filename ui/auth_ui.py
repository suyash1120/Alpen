from nicegui import ui

from ui.theme import apply_base_theme


def show_auth_screen(on_login, on_signup, submit_on_enter=True):
    """Display Alpen's login and signup interface matching the chat UI theme."""
    apply_base_theme()

    with ui.column().classes(
        'relative z-10 w-full min-h-screen items-center justify-center p-4 sm:p-6'
    ):
        with ui.card().classes(
            'glass-strong w-full max-w-md p-6 sm:p-8 rounded-3xl shadow-lg'
        ):
            # Branding
            with ui.column().classes('w-full items-center gap-1 mb-4'):
                ui.image('alpenlogo1.png').classes('alpen-logo')
                ui.label('Your AI companion, wherever you go.').classes(
                    'text-sm text-center'
                ).style('color: #64748b;')

            # Login / Signup tabs
            with ui.tabs().classes('w-full').props(
                'active-color=primary indicator-color=primary dense'
            ).style('color: #64748b;') as tabs:
                login_tab = ui.tab('Login')
                signup_tab = ui.tab('Sign Up')

            with ui.tab_panels(tabs, value=login_tab).classes(
                'w-full bg-transparent'
            ):
                # LOGIN PANEL
                with ui.tab_panel(login_tab).classes('px-0 pt-4 pb-0 gap-3'):
                    email_login = ui.input(
                        'Email address',
                        placeholder='you@example.com'
                    ).classes('w-full').props('outlined rounded stack-label')

                    password_login = ui.input(
                        'Password',
                        password=True,
                        password_toggle_button=True
                    ).classes('w-full').props('outlined rounded stack-label')

                    def submit_login():
                        on_login(email_login.value, password_login.value)

                    if submit_on_enter:
                        password_login.on('keydown.enter', submit_login)

                    ui.button(
                        'Login',
                        on_click=submit_login
                    ).props('unelevated no-caps').classes(
                        'brand-gradient w-full mt-2 py-2.5 rounded-full '
                        'text-white font-medium shadow-sm'
                    )

                # SIGNUP PANEL
                with ui.tab_panel(signup_tab).classes('px-0 pt-4 pb-0 gap-3'):
                    email_signup = ui.input(
                        'Email address',
                        placeholder='you@example.com'
                    ).classes('w-full').props('outlined rounded stack-label')

                    password_signup = ui.input(
                        'Password',
                        password=True,
                        password_toggle_button=True
                    ).classes('w-full').props('outlined rounded stack-label')

                    confirm_password = ui.input(
                        'Confirm password',
                        password=True,
                        password_toggle_button=True
                    ).classes('w-full').props('outlined rounded stack-label')

                    def submit_signup():
                        if on_signup:
                            on_signup(
                                email_signup.value,
                                password_signup.value,
                                confirm_password.value
                            )

                    if submit_on_enter:
                        confirm_password.on('keydown.enter', submit_signup)

                    ui.button(
                        'Create Account',
                        on_click=submit_signup
                    ).props('unelevated no-caps').classes(
                        'brand-gradient w-full mt-2 py-2.5 rounded-full '
                        'text-white font-medium shadow-sm'
                    )
