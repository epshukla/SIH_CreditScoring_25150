"""
Configuration settings for the Flask application
"""
import os
from pathlib import Path

# Base directory
BASE_DIR = Path(__file__).resolve().parent.parent.parent

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # CORS settings
    CORS_HEADERS = 'Content-Type'

    # Data paths
    DATA_PROCESSED = BASE_DIR / 'data' / 'processed'
    MODELS_DIR = BASE_DIR / 'models'

    # Model settings
    MODEL_VERSION = '1.0.0'

    # API settings
    API_VERSION = 'v1'
    API_PREFIX = f'/api/{API_VERSION}'

class DevelopmentConfig(Config):
    """Development configuration"""
    DEBUG = True
    TESTING = False

class ProductionConfig(Config):
    """Production configuration"""
    DEBUG = False
    TESTING = False

class TestingConfig(Config):
    """Testing configuration"""
    DEBUG = True
    TESTING = True

config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'testing': TestingConfig,
    'default': DevelopmentConfig
}
