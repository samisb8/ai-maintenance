from flask import Flask
import os

def create_app(config_name=None):
    """Factory pour créer l'application Flask"""
    
    app = Flask(__name__)
    
    # Configuration
    if config_name == 'development' or config_name is None:
        from config.environments.development import DevelopmentConfig
        app.config.from_object(DevelopmentConfig)
    
    # Initialiser extensions
    from app.core.extensions import init_extensions
    init_extensions(app)
    
    # Importer modèles (pour créer les tables)
    from app.core import models
    
    # Routes de test
    @app.route('/')
    def index():
        return """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Maintenance AI Dashboard</title>
            <style>
                body { font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }
                .container { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 2px 10px rgba(0,0,0,0.1); }
                h1 { color: #2c3e50; margin-bottom: 20px; }
                ul { list-style: none; padding: 0; }
                li { margin: 10px 0; }
                a { display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px; }
                a:hover { background: #2980b9; }
                .status { color: #27ae60; font-weight: bold; }
            </style>
        </head>
        <body>
            <div class="container">
                <h1>🚀 Maintenance AI Dashboard</h1>
                <p class="status">✅ Application démarrée avec succès!</p>
                <p>🗄️ Base de données: PostgreSQL connectée</p>
                
                <h3>🔧 Tests disponibles:</h3>
                <ul>
                    <li><a href="/test-db">📊 Tester base de données</a></li>
                    <li><a href="/zones">📍 Voir zones industrielles</a></li>
                    <li><a href="/stats">📈 Statistiques système</a></li>
                </ul>
                
                <h3>🎛️ Dashboards (à venir):</h3>
                <ul>
                    <li><a href="/operator" style="background: #e74c3c;">👷 Vue Opérateur</a></li>
                    <li><a href="/manager" style="background: #f39c12;">👔 Vue Manager</a></li>
                    <li><a href="/engineer" style="background: #9b59b6;">🔬 Vue Ingénieur</a></li>
                </ul>
            </div>
        </body>
        </html>
        """
    
    @app.route('/test-db')
    def test_db():
        from app.core.models import Zone, WorkOrder, Equipment, Prediction
        
        zones_count = Zone.query.count()
        orders_count = WorkOrder.query.count()
        equipment_count = Equipment.query.count()
        predictions_count = Prediction.query.count()
        
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Test Base de Données</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
                .container {{ background: white; padding: 30px; border-radius: 10px; }}
                .success {{ color: #27ae60; font-size: 24px; margin-bottom: 20px; }}
                .stats {{ background: #ecf0f1; padding: 20px; border-radius: 5px; }}
                .stat-item {{ margin: 10px 0; padding: 10px; background: white; border-left: 4px solid #3498db; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📊 Test Base de Données</h1>
                <div class="success">✅ Connexion PostgreSQL réussie!</div>
                
                <div class="stats">
                    <h3>📈 Statistiques des tables:</h3>
                    <div class="stat-item">🏭 <strong>Zones:</strong> {zones_count}</div>
                    <div class="stat-item">📋 <strong>Ordres de travail:</strong> {orders_count}</div>
                    <div class="stat-item">⚙️ <strong>Équipements:</strong> {equipment_count}</div>
                    <div class="stat-item">🔮 <strong>Prédictions:</strong> {predictions_count}</div>
                </div>
                
                <p><a href="/" style="display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px;">← Retour accueil</a></p>
            </div>
        </body>
        </html>
        """
    
    @app.route('/zones')
    def list_zones():
        from app.core.models import Zone
        zones = Zone.query.all()
        
        zones_html = ""
        for zone in zones:
            zones_html += f"""
            <div class="zone-card">
                <h4>🏭 {zone.zone_code}</h4>
                <p><strong>{zone.zone_name}</strong></p>
                <p>{zone.description}</p>
            </div>
            """
        
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Zones Industrielles</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
                .container {{ background: white; padding: 30px; border-radius: 10px; }}
                .zone-card {{ background: #ecf0f1; margin: 15px 0; padding: 20px; border-radius: 8px; border-left: 5px solid #3498db; }}
                .zone-card h4 {{ margin: 0 0 10px 0; color: #2c3e50; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📍 Zones Industrielles</h1>
                <p>Nombre total de zones: <strong>{len(zones)}</strong></p>
                {zones_html}
                <p><a href="/" style="display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px;">← Retour accueil</a></p>
            </div>
        </body>
        </html>
        """
    
    @app.route('/stats')
    def stats():
        from app.core.models import Zone, WorkOrder, Equipment, User, Alert
        from app.core.extensions import db
        
        # Statistiques générales
        total_zones = Zone.query.count()
        total_orders = WorkOrder.query.count()
        total_equipment = Equipment.query.count()
        total_users = User.query.count()
        total_alerts = Alert.query.count()
        
        return f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Statistiques Système</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; background: #f5f5f5; }}
                .container {{ background: white; padding: 30px; border-radius: 10px; }}
                .stats-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 20px; margin: 20px 0; }}
                .stat-card {{ background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; }}
                .stat-number {{ font-size: 36px; font-weight: bold; margin: 10px 0; }}
                .stat-label {{ font-size: 14px; opacity: 0.9; }}
            </style>
        </head>
        <body>
            <div class="container">
                <h1>📈 Statistiques Système</h1>
                
                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-number">{total_zones}</div>
                        <div class="stat-label">🏭 Zones industrielles</div>
                    </div>
                    <div class="stat-card" style="background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);">
                        <div class="stat-number">{total_orders}</div>
                        <div class="stat-label">📋 Ordres de travail</div>
                    </div>
                    <div class="stat-card" style="background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);">
                        <div class="stat-number">{total_equipment}</div>
                        <div class="stat-label">⚙️ Équipements</div>
                    </div>
                    <div class="stat-card" style="background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);">
                        <div class="stat-number">{total_users}</div>
                        <div class="stat-label">👤 Utilisateurs</div>
                    </div>
                    <div class="stat-card" style="background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);">
                        <div class="stat-number">{total_alerts}</div>
                        <div class="stat-label">🚨 Alertes</div>
                    </div>
                </div>
                
                <p><a href="/" style="display: inline-block; padding: 10px 20px; background: #3498db; color: white; text-decoration: none; border-radius: 5px;">← Retour accueil</a></p>
            </div>
        </body>
        </html>
        """
    
    # Routes futures (placeholders)
    @app.route('/operator')
    def operator():
        return "<h1>👷 Dashboard Opérateur</h1><p>À venir dans l'étape 3...</p><a href='/'>← Retour</a>"
    
    @app.route('/manager')
    def manager():
        return "<h1>👔 Dashboard Manager</h1><p>À venir dans l'étape 3...</p><a href='/'>← Retour</a>"
    
    @app.route('/engineer')
    def engineer():
        return "<h1>🔬 Dashboard Ingénieur</h1><p>À venir dans l'étape 3...</p><a href='/'>← Retour</a>"
    
    return app