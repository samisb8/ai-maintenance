from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_cors import CORS

# Extensions globales
db = SQLAlchemy()
login_manager = LoginManager()
cors = CORS()

def init_extensions(app):
    """Initialiser toutes les extensions Flask"""
    
    # Base de données
    db.init_app(app)
    
    # Authentification
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Connexion requise'
    
    # CORS pour API
    cors.init_app(app)
    
    return app