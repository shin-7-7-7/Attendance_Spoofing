from workers import WorkerEntrypoint, wsgi
from app import create_app

app = create_app()

class Default(WorkerEntrypoint):
    async def fetch(self, request):
        return await wsgi.fetch(app, request, self.env)
