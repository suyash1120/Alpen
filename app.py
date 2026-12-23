import asyncio
from nicegui import ui

ui.colors(primary='#1e3a5f')

ui.add_css('''
    body {
        background: linear-gradient(180deg, #f3f6fa 0%, #e7eef5 100%);
        background-attachment: fixed;
        color: #0f172a;
        overflow: hidden;
    }
    .nicegui-content { padding: 0; }
    .app {
        position: relative;
        height: 100vh;
        height: 100dvh;
        display: flex;
        flex-direction: column;
        z-index: 1;
    }
    .mountain-bg {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        height: 30vh;
        pointer-events: none;
        z-index: 0;
    }
    .glass {
        background: rgba(255, 255, 255, 0.72) !important;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(203, 213, 225, 0.6) !important;
    }
    .glass-strong {
        background: rgba(255, 255, 255, 0.92) !important;
        backdrop-filter: blur(16px);
        -webkit-backdrop-filter: blur(16px);
        border: 1px solid rgba(203, 213, 225, 0.75) !important;
    }
    .user-pill {
        background: #1e3a5f;
        color: #f8fafc;
        box-shadow: 0 4px 12px rgba(30, 58, 95, 0.12);
    }
    .brand-gradient {
        background: linear-gradient(135deg, #1e3a5f, #3b6998);
    }
    .q-field__native { font-size: 15.5px !important; color: #0f172a !important; }
    .q-field__native::placeholder { color: #64748b !important; }
    .markdown-body p { margin-bottom: 0.65rem; line-height: 1.7; color: #1e293b; }
    .markdown-body p:last-child { margin-bottom: 0; }
    .markdown-body code {
        background: rgba(30, 58, 95, 0.08);
        color: #1e3a5f;
        padding: 2px 6px;
        border-radius: 6px;
        font-size: 0.9em;
    }
    .markdown-body pre {
        background: #ffffff;
        border: 1px solid #e2e8f0;
        padding: 14px;
        border-radius: 14px;
        overflow-x: auto;
    }
    .markdown-body pre code {
        background: none;
        padding: 0;
        color: #0f172a;
    }

    /* Smooth center -> bottom transition for the input box */
    .composer-wrap {
        position: fixed;
        left: 50%;
        width: 100%;
        max-width: 46rem;
        padding: 0 16px;
        transform: translateX(-50%);
        transition: top 0.45s cubic-bezier(0.22, 1, 0.36, 1),
                    bottom 0.45s cubic-bezier(0.22, 1, 0.36, 1),
                    transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
        z-index: 10;
    }
    .composer-center {
        top: 50%;
        bottom: auto;
        transform: translate(-50%, -50%);
    }
    .composer-bottom {
        top: auto;
        bottom: 20px;
        transform: translate(-50%, 0);
    }
''')

# Single minimal, faint mountain silhouette
MOUNTAIN_SVG = '''
<svg class="mountain-bg" viewBox="0 0 1440 280" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">
  <path d="M0,280 L0,190 L220,125 L410,195 L660,95 L880,185 L1120,115 L1310,175 L1440,145 L1440,280 Z"
        fill="rgba(30, 58, 95, 0.05)" />
</svg>
'''

def logo_svg(size: int = 24, color: str = '#ffffff') -> str:
    return f'''
    <svg width="{size}" height="{size}" viewBox="0 0 32 32" fill="none" xmlns="http://www.w3.org/2000/svg">
      <circle cx="22.5" cy="8.5" r="2.6" fill="#fdba8c" />
      <path d="M4 25L13.5 9L19.5 19L22.5 14L28 25H4Z" stroke="{color}" stroke-width="2.2" stroke-linejoin="round" />
      <path d="M11 13.5L13.5 15L15.8 13" stroke="{color}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
    </svg>
    '''

APP_NAME = 'Alpen'
chat = {'id': 0, 'busy': False, 'docked': False}


def dock_to_bottom():
    """Slide the composer from center to bottom once user starts typing."""
    if not chat['docked']:
        chat['docked'] = True
        welcome_title.set_visibility(False)
        disclaimer.set_visibility(True)
        composer.classes(remove='composer-center', add='composer-bottom')


def add_user_message(text: str):
    with messages:
        with ui.row().classes('w-full justify-end my-3'):
            ui.label(text).classes(
                'user-pill px-5 py-2.5 rounded-full '
                'max-w-[85%] sm:max-w-[75%] text-[15px] leading-relaxed whitespace-pre-wrap'
            )


def add_ai_message(text: str):
    with messages:
        with ui.row().classes('w-full items-start gap-3.5 no-wrap my-4'):
            with ui.element('div').classes(
                'w-8 h-8 rounded-full brand-gradient '
                'flex items-center justify-center shrink-0 mt-0.5 shadow-sm'
            ):
                ui.html(logo_svg(size=18, color='#ffffff'))

            ui.markdown(text).classes(
                'markdown-body flex-grow text-[15.5px] min-w-0 pt-0.5'
            )


def reset_chat():
    chat['id'] += 1
    chat['busy'] = False
    chat['docked'] = False
    messages.clear()
    messages.set_visibility(False)
    message_input.value = ''
    welcome_title.set_visibility(True)
    disclaimer.set_visibility(False)
    composer.classes(remove='composer-bottom', add='composer-center')


def on_type(e):
    if e.value and e.value.strip():
        dock_to_bottom()


async def send_message():
    message = message_input.value.strip()
    if not message or chat['busy']:
        return

    dock_to_bottom()
    messages.set_visibility(True)

    current = chat['id']
    chat['busy'] = True
    message_input.value = ''
    send_btn.disable()

    add_user_message(message)

    with messages:
        with ui.row().classes('w-full items-center gap-3.5 no-wrap my-4') as typing:
            with ui.element('div').classes(
                'w-8 h-8 rounded-full brand-gradient '
                'flex items-center justify-center shrink-0 shadow-sm'
            ):
                ui.html(logo_svg(size=18, color='#ffffff'))
            ui.spinner('dots', size='1.5rem', color='primary')

    scroll_area.scroll_to(percent=1.0)

    # Replace with your Gemini call
    await asyncio.sleep(1)
    if current != chat['id']:
        return

    typing.delete()
    add_ai_message(
        f"**{APP_NAME} is ready!**\n\n"
        "Plug in your `gemini-3.5-flash-lite` response here—**markdown**, lists, and `code blocks` will render cleanly right on the canvas."
    )
    scroll_area.scroll_to(percent=1.0)
    chat['busy'] = False
    send_btn.enable()


# Minimal background mountain silhouette
ui.html(MOUNTAIN_SVG)

# -----------------------------
# Layout
# -----------------------------
with ui.column().classes('app w-full no-wrap gap-0'):

    # Minimal Floating Header
    with ui.row().classes('w-full max-w-4xl mx-auto items-center justify-between px-4 sm:px-6 py-3 shrink-0'):
        with ui.row().classes('glass rounded-full pl-1.5 pr-3.5 py-1 items-center gap-2 shadow-xs'):
            with ui.element('div').classes('w-7 h-7 rounded-full brand-gradient flex items-center justify-center'):
                ui.html(logo_svg(size=16, color='#ffffff'))
            ui.label(APP_NAME).classes('text-sm font-semibold tracking-tight').style('color: #0f172a;')

        ui.button('New chat', icon='add', on_click=reset_chat) \
            .props('flat no-caps dense') \
            .classes('glass rounded-full px-3.5 py-1.5 text-sm shadow-xs') \
            .style('color: #1e3a5f;')

    # Conversation Scroll Area
    scroll_area = ui.scroll_area().classes('w-full flex-grow')
    with scroll_area:
        with ui.column().classes('w-full max-w-3xl mx-auto px-4 sm:px-6 pb-28 pt-4'):
            messages = ui.column().classes('w-full gap-1')
            messages.set_visibility(False)

# Floating Composer (starts centered, slides to bottom when typing)
with ui.column().classes('composer-wrap composer-center items-center gap-3') as composer:
    welcome_title = ui.label('Where shall we climb today?').classes(
        'text-2xl sm:text-3xl font-semibold tracking-tight text-center mb-1'
    ).style('color: #0f172a;')

    with ui.row().classes(
        'glass-strong w-full items-center no-wrap gap-2 rounded-full shadow-md '
        'pl-5 pr-2 py-2'
    ):
        message_input = ui.input(
            placeholder=f'Ask {APP_NAME} anything...',
            on_change=on_type,
        ).classes('flex-grow').props('borderless dense autofocus')
        message_input.on('keydown.enter', send_message)

        send_btn = ui.button(icon='arrow_upward', on_click=send_message) \
            .props('round unelevated color=primary size=sm aria-label="Send"') \
            .classes('brand-gradient shadow-sm')

    disclaimer = ui.label(f'{APP_NAME} can make mistakes. Verify important information.').classes(
        'text-[11px]'
    ).style('color: #64748b;')
    disclaimer.set_visibility(False)

ui.run(title=APP_NAME, favicon='🏔️')