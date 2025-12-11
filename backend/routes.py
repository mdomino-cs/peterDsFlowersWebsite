# This file defines the routes for the Flask application.
# A Blueprint is a way to organize a group of related views and other code.
# Instead of registering views and other code directly with an application,
# they are registered with a blueprint. Then the blueprint is registered with
# the application when it is available in a factory function.

from flask import Blueprint, jsonify, render_template
from .models import get_users

# Here, we're creating a Blueprint named 'main'.
main_routes = Blueprint('main', __name__)

# A route is a URL pattern that is mapped to a Python function.
# When a user accesses the URL, the associated function is called.

# This route handles the root URL ('/').
# It serves the main HTML page for the React application.
@main_routes.route('/')
def index():
    # render_template looks for files in the 'templates' folder.
    # In this case, it's serving the entry point for our React app.
    return render_template('index.html')

# This is an API route. It provides data to the frontend.
# It's a good practice to prefix API routes with '/api'.
@main_routes.route('/api/users')
def users():
    # jsonify converts the Python dictionary (or list) into a JSON response.
    return jsonify(get_users())

# This route was added to provide a simple "hello" message.
# The frontend React app was trying to fetch from this endpoint.
@main_routes.route('/api/hello')
def hello():
    return jsonify({"message": "Hello from Flask!"})
