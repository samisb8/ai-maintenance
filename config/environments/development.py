import os

class DevelopmentConfig:
    """Configuration développement"""
    
    # Flask Core
    SECRET_KEY = 'dev-secret-key-maintenance-ai-2024'
    DEBUG = True
    
    # Database PostgreSQL avec ton mot de passe
    SQLALCHEMY_DATABASE_URI = 'postgresql://maintenance_user:siro12345@localhost:5432/maintenance_db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True  # Voir les requêtes SQL
    
    # Configuration app
    UPLOAD_FOLDER = 'uploads'
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB