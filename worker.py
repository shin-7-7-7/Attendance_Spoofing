from flask import Flask
from workers import wsgi

from app import create_app

app = create_app()

Default = wsgi.entrypoint(app)
