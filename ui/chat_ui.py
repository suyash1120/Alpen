from nicegui import ui

from ui.theme import apply_base_theme

LOGO_ICON = '''
<svg width="18" height="18" viewBox="0 0 32 32" fill="none">
  <circle cx="22.5" cy="8.5" r="2.6" fill="#fdba8c" />
  <path d="M4 25L13.5 9L19.5 19L22.5 14L28 25H4Z" stroke="#fff" stroke-width="2.2" stroke-linejoin="round" />
  <path d="M11 13.5L13.5 15L15.8 13" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" />
</svg>
'''

CHAT_CSS = '''
    body { overflow: hidden; }
    .app { position: relative; height: 100dvh; display: flex; flex-direction: column; z-index: 1; }
    .user-pill { background: #1e3a5f; color: #f8fafc; box-shadow: 0 4px 12px rgba(30, 58, 95, 0.12); }
    .markdown-body p { margin-bottom: 0.65rem; line-height: 1.7; color: #1e293b; }
    .markdown-body p:last-child { margin-bottom: 0; }
    .markdown-body code { background: rgba(30, 58, 95, 0.08); color: #1e3a5f; padding: 2px 6px; border-radius: 6px; font-size: 0.9em; }
    .markdown-body pre { background: #fff; border: 1px solid #e2e8f0; padding: 14px; border-radius: 14px; overflow-x: auto; }
    .markdown-body pre code { background: none; padding: 0; color: #0f172a; }
    .composer-wrap {
        position: fixed; left: 50%; width: 100%; max-width: 46rem; padding: 0 16px;
        transition: top 0.45s cubic-bezier(0.22, 1, 0.36, 1), bottom 0.45s cubic-bezier(0.22, 1, 0.36, 1), transform 0.45s cubic-bezier(0.22, 1, 0.36, 1);
        z-index: 10;
    }
    .composer-center { top: 50%; transform: translate(-50%, -50%); }
    .composer-bottom { bottom: 20px; transform: translate(-50%, 0); }
'''


def show_chat_screen(app_name: str, gemini_chat, on_logout):
    """Display Alpen's main chat interface for an authenticated visitor."""
    apply_base_theme()
    ui.add_css(CHAT_CSS)

    chat = {'id': 0, 'busy': False, 'docked': False}

    def ai_row():
        """Create a reusable AI message row with the Alpen avatar."""
        with messages:
            row = ui.row().classes('w-full items-start gap-3.5 no-wrap my-4')
            with row:
                with ui.element('div').classes(
                    'w-8 h-8 rounded-full brand-gradient flex items-center '
                    'justify-center shrink-0 mt-0.5 shadow-sm'
                ):
                    ui.html(LOGO_ICON, sanitize=False)
        return row

    def dock_to_bottom():
        if not chat['docked']:
            chat['docked'] = True
            welcome_title.set_visibility(False)
            disclaimer.set_visibility(True)
            composer.classes(remove='composer-center', add='composer-bottom')

    def reset_chat():
        chat.update(id=chat['id'] + 1, busy=False, docked=False)
        gemini_chat.reset()
        messages.clear()
        messages.set_visibility(False)
        message_input.value = ''
        welcome_title.set_visibility(True)
        disclaimer.set_visibility(False)
        composer.classes(remove='composer-bottom', add='composer-center')
        send_btn.enable()

    async def send_message():
        message = (message_input.value or '').strip()
        if not message or chat['busy']:
            return

        dock_to_bottom()
        messages.set_visibility(True)
        current = chat['id']
        chat['busy'] = True
        message_input.value = ''
        send_btn.disable()

        with messages:
            with ui.row().classes('w-full justify-end my-3'):
                ui.label(message).classes(
                    'user-pill px-5 py-2.5 rounded-full max-w-[85%] '
                    'sm:max-w-[75%] text-[15px] leading-relaxed whitespace-pre-wrap'
                )

        typing_row = ai_row()
        with typing_row:
            ui.spinner('dots', size='1.5rem', color='primary')
        scroll_area.scroll_to(percent=1.0)

        ai_markdown = None
        response_text = ''

        try:
            async for chunk in gemini_chat.stream_reply(message):
                if current != chat['id']:
                    return
                if ai_markdown is None:
                    typing_row.delete()
                    with ai_row():
                        ai_markdown = ui.markdown('').classes(
                            'markdown-body flex-grow text-[15.5px] min-w-0 pt-0.5'
                        )
                response_text += chunk
                ai_markdown.set_content(response_text)
                scroll_area.scroll_to(percent=1.0)

            if current != chat['id']:
                return
            if not response_text:
                raise RuntimeError('Gemini returned an empty response.')

        except Exception as error:
            print(f'Gemini error: {error}')
            if current == chat['id']:
                if ai_markdown is None:
                    typing_row.delete()
                    with ai_row():
                        ui.markdown(
                            'Sorry, I could not generate a response. Please try again.'
                        ).classes('markdown-body flex-grow text-[15.5px] min-w-0 pt-0.5')
                else:
                    ai_markdown.set_content(
                        response_text + '\n\n⚠️ Response interrupted. Please try again.'
                    )
        finally:
            if current == chat['id']:
                chat['busy'] = False
                send_btn.enable()
                scroll_area.scroll_to(percent=1.0)

    with ui.column().classes('app w-full no-wrap gap-0'):
        with ui.row().classes(
            'w-full max-w-4xl mx-auto items-center '
            'justify-between px-4 sm:px-6 py-3 shrink-0'
        ):
            ui.image('alpenlogo1.png') \
                .classes('alpen-logo cursor-pointer') \
                .on('click', reset_chat)

            with ui.row().classes('items-center gap-2'):
                ui.button(
                    'New chat',
                    icon='add',
                    on_click=reset_chat
                ).props('flat no-caps dense') \
                 .classes('glass rounded-full px-3.5 py-1.5 text-sm shadow-xs') \
                 .style('color: #1e3a5f;')

                ui.button(
                    'Logout',
                    icon='logout',
                    on_click=on_logout
                ).props('flat no-caps dense') \
                 .classes('rounded-full text-sm') \
                 .style('color: #1e3a5f;')

        scroll_area = ui.scroll_area().classes('w-full flex-grow')

        with scroll_area:
            with ui.column().classes(
                'w-full max-w-3xl mx-auto px-4 sm:px-6 pb-28 pt-4'
            ):
                messages = ui.column().classes('w-full gap-1')
                messages.set_visibility(False)

    with ui.column().classes(
        'composer-wrap composer-center items-center gap-3'
    ) as composer:

        welcome_title = ui.label(
            'Where shall we climb today?'
        ).classes(
            'text-2xl sm:text-3xl font-semibold '
            'tracking-tight text-center mb-1'
        ).style('color: #0f172a;')

        with ui.row().classes(
            'glass-strong w-full items-center no-wrap '
            'gap-2 rounded-full shadow-md pl-5 pr-2 py-2'
        ):
            message_input = ui.input(
                placeholder=f'Ask {app_name} anything...',
                on_change=lambda e: (
                    e.value and e.value.strip() and dock_to_bottom()
                ),
            ).classes('flex-grow').props(
                'borderless dense autofocus'
            )

            message_input.on('keydown.enter', send_message)

            send_btn = ui.button(
                icon='arrow_upward',
                on_click=send_message
            ).props(
                'round unelevated color=primary size=sm aria-label="Send"'
            ).classes('brand-gradient shadow-sm')

        disclaimer = ui.label(
            f'{app_name} can make mistakes. Verify important information.'
        ).classes('text-[11px]').style('color: #64748b;')

        disclaimer.set_visibility(False)