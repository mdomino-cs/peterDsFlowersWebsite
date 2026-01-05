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

@main_routes.route('/contact')
def contact():
    return render_template('contact.html')

@main_routes.route('/seasonal_info')
def seasonal_info():
    return render_template('seasonal_info.html')