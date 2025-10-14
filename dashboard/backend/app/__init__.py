"""
Flask application factory
"""
from flask import Flask
from flask_cors import CORS
from config.config import config

def create_app(config_name='development'):
    """Create and configure the Flask application"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Enable CORS
    CORS(app)

    # Register blueprints
    from app.routes import api_bp
    app.register_blueprint(api_bp, url_prefix=app.config['API_PREFIX'])

    # Health check route
    @app.route('/health')
    def health():
        return {'status': 'healthy', 'version': app.config['MODEL_VERSION']}, 200

    return app
