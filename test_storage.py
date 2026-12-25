
from nicegui import app, ui, Client
from config import ALPEN_STORAGE_SECRET


@ui.page('/')
async def index(client: Client):
    await client.connected()

    storage = app.storage.user

    count = storage.get('visits', 0) + 1
    storage['visits'] = count

    ui.label(f'NiceGUI storage is working! Visits: {count}')


ui.run(
    title='Alpen Storage Test',
    storage_secret=ALPEN_STORAGE_SECRET,
    port=8081,
)
