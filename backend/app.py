from flask import Flask
from flask_cors import CORS
from .routes import main_routes
from .models import init_db

def create_app():
    app = Flask(__name__)
    CORS(app)

    init_db()

    app.register_blueprint(main_routes)

    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
