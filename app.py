from app import create_app
from app.core.extensions import db
from dotenv import load_dotenv
import os

# Charger variables environnement
load_dotenv()

# Créer application
app = create_app('development')

def create_tables_and_zones():
    """Créer tables et zones de base"""
    with app.app_context():
        print("🏗️ Création des tables...")
        db.create_all()
        
        # Créer zones de base si pas existantes
        from app.core.models import Zone
        zones_data = [
            ('JF01_PAP', 'Production Ammoniac Primaire', 'Zone production principale ammoniac'),
            ('JF01_DAP', 'Distribution Ammoniac Primaire', 'Zone distribution et stockage ammoniac'), 
            ('JF01_OSBL', 'Outside Battery Limits', 'Utilités et services auxiliaires'),
            ('JF01_SAP', 'Sulfate Ammoniac Primaire', 'Production sulfate d\'ammoniac')
        ]
        
        zones_created = 0
        for code, name, desc in zones_data:
            if not Zone.query.filter_by(zone_code=code).first():
                zone = Zone(zone_code=code, zone_name=name, description=desc)
                db.session.add(zone)
                zones_created += 1
        
        if zones_created > 0:
            db.session.commit()
            print(f"📍 {zones_created} zones créées!")
        else:
            print("📍 Zones déjà existantes")
        
        print("✅ Base de données initialisée!")

if __name__ == '__main__':
    print("🚀 Démarrage Maintenance AI Dashboard...")
    print("📊 Base de données: PostgreSQL")
    
    # Initialiser DB au démarrage
    try:
        create_tables_and_zones()
    except Exception as e:
        print(f"❌ Erreur DB: {e}")
        print("🔧 Vérifiez que PostgreSQL est démarré")
        exit(1)
    
    print("🌐 URL: http://127.0.0.1:5000")
    print("🔧 Mode DEBUG activé")
    print("-" * 50)
    
    app.run(host='0.0.0.0', port=5000, debug=True)