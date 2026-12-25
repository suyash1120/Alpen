from nicegui import ui

MOUNTAIN_SVG = '''
<svg class="mountain-bg" viewBox="0 0 1440 280" preserveAspectRatio="xMidYMax slice">
  <path d="M0,280 L0,190 L220,125 L410,195 L660,95 L880,185 L1120,115 L1310,175 L1440,145 L1440,280 Z" fill="rgba(30, 58, 95, 0.05)" />
</svg>
'''

BASE_THEME_CSS = '''
    body {
        background: linear-gradient(180deg, #f3f6fa 0%, #e7eef5 100%);
        background-attachment: fixed;
        color: #0f172a;
    }
    .nicegui-content { padding: 0; }
    .mountain-bg { position: fixed; bottom: 0; left: 0; width: 100%; height: 30vh; pointer-events: none; z-index: 0; }
    .alpen-logo { height: clamp(64px, 8vw, 96px); width: auto; object-fit: contain; mix-blend-mode: multiply; display: block; }
    .glass { background: rgba(255, 255, 255, 0.72) !important; backdrop-filter: blur(12px); border: 1px solid rgba(203, 213, 225, 0.6) !important; }
    .glass-strong { background: rgba(255, 255, 255, 0.92) !important; backdrop-filter: blur(16px); border: 1px solid rgba(203, 213, 225, 0.75) !important; }
    .brand-gradient { background: linear-gradient(135deg, #1e3a5f, #3b6998); }
    .q-field__native { font-size: 15.5px !important; color: #0f172a !important; }
    .q-field__native::placeholder { color: #64748b !important; }
'''


def apply_base_theme():
    """Apply Alpen's shared light alpine theme and mountain backdrop."""
    ui.colors(primary='#1e3a5f')
    ui.add_css(BASE_THEME_CSS)
    ui.html(MOUNTAIN_SVG, sanitize=False)