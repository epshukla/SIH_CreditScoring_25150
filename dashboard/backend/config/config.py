"""
Configuration settings for the Flask application
"""
import os
from pathlib import Path

# Base directory - go up from backend/config/config.py to project root
# config.py -> config/ -> backend/ -> dashboard/ -> CreditPredictor/
BASE_DIR = Path(__file__).resolve().parent.parent.parent.parent

class Config:
    """Base configuration"""
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-secret-key-change-in-production'

    # CORS settings
    CORS_HEADERS = 'Content-Type'

    # Data paths
    DATA_PROCESSED = BASE_DIR / 'data' / 'processed'
    DATA_RAW = BASE_DIR / 'data' / 'raw'
    MODELS_DIR = BASE_DIR / 'models'
    REPORTS_DIR = BASE_DIR / 'reports'

    # Source scripts path
    SRC_DIR = BASE_DIR / 'src'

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
