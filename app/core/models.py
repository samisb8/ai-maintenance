from app.core.extensions import db
from flask_login import UserMixin
from datetime import datetime

class User(UserMixin, db.Model):
    """Utilisateurs du système"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    role = db.Column(db.String(20), nullable=False, default='operator')
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<User {self.username}>'

class Zone(db.Model):
    """Zones industrielles"""
    __tablename__ = 'zones'
    
    id = db.Column(db.Integer, primary_key=True)
    zone_code = db.Column(db.String(20), unique=True, nullable=False)
    zone_name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    
    # Relations
    work_orders = db.relationship('WorkOrder', backref='zone', lazy=True)
    equipment = db.relationship('Equipment', backref='zone', lazy=True)
    
    def __repr__(self):
        return f'<Zone {self.zone_code}>'

class WorkOrder(db.Model):
    """Ordres de travail (tes données Excel)"""
    __tablename__ = 'work_orders'
    
    id = db.Column(db.Integer, primary_key=True)
    order_number = db.Column(db.String(20), unique=True, nullable=False)
    order_type = db.Column(db.String(10), nullable=False)  # ZCOR, ZPRV, ZEST
    
    # Statuts
    system_status = db.Column(db.String(100))
    user_status = db.Column(db.String(50))
    work_type = db.Column(db.String(10))
    
    # Dates
    entry_date = db.Column(db.DateTime, default=datetime.utcnow)
    planned_start_date = db.Column(db.DateTime)
    planned_end_date = db.Column(db.DateTime)
    closure_date = db.Column(db.DateTime)
    
    # Coûts
    budgeted_cost = db.Column(db.Float, default=0.0)
    actual_cost = db.Column(db.Float, default=0.0)
    
    # Description
    description = db.Column(db.Text)
    nlp_category = db.Column(db.String(50))  # Classification IA
    
    # Personnel
    entered_by = db.Column(db.String(100))
    
    # Relations
    zone_id = db.Column(db.Integer, db.ForeignKey('zones.id'), nullable=False)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'))
    
    def __repr__(self):
        return f'<WorkOrder {self.order_number}>'

class Equipment(db.Model):
    """Équipements industriels"""
    __tablename__ = 'equipment'
    
    id = db.Column(db.Integer, primary_key=True)
    equipment_code = db.Column(db.String(100), unique=True, nullable=False)
    equipment_name = db.Column(db.String(200), nullable=False)
    equipment_type = db.Column(db.String(100))
    
    # Localisation
    zone_id = db.Column(db.Integer, db.ForeignKey('zones.id'), nullable=False)
    technical_position = db.Column(db.String(200))
    
    # QR Code pour scanner
    qr_code = db.Column(db.String(200), unique=True)
    
    # Maintenance
    last_maintenance_date = db.Column(db.DateTime)
    maintenance_interval_days = db.Column(db.Integer, default=30)
    
    # Relations
    work_orders = db.relationship('WorkOrder', backref='equipment', lazy=True)
    predictions = db.relationship('Prediction', backref='equipment', lazy=True)
    
    def __repr__(self):
        return f'<Equipment {self.equipment_code}>'

class Prediction(db.Model):
    """Prédictions IA pannes"""
    __tablename__ = 'predictions'
    
    id = db.Column(db.Integer, primary_key=True)
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'), nullable=False)
    
    # Prédiction
    failure_probability = db.Column(db.Float, nullable=False)  # 0.0 à 1.0
    predicted_failure_date = db.Column(db.DateTime)
    days_to_failure = db.Column(db.Integer)
    risk_level = db.Column(db.String(20))  # LOW, MEDIUM, HIGH, CRITICAL
    
    # Métadonnées
    model_version = db.Column(db.String(50))
    prediction_date = db.Column(db.DateTime, default=datetime.utcnow)
    confidence_score = db.Column(db.Float)
    
    def __repr__(self):
        return f'<Prediction {self.equipment_id}: {self.failure_probability:.2f}>'

class Alert(db.Model):
    """Alertes système"""
    __tablename__ = 'alerts'
    
    id = db.Column(db.Integer, primary_key=True)
    alert_type = db.Column(db.String(50), nullable=False)  # prediction, budget, maintenance
    severity = db.Column(db.String(20), nullable=False)    # info, warning, critical
    title = db.Column(db.String(200), nullable=False)
    message = db.Column(db.Text, nullable=False)
    
    # Références
    equipment_id = db.Column(db.Integer, db.ForeignKey('equipment.id'))
    zone_id = db.Column(db.Integer, db.ForeignKey('zones.id'))
    work_order_id = db.Column(db.Integer, db.ForeignKey('work_orders.id'))
    
    # Status
    is_read = db.Column(db.Boolean, default=False)
    is_resolved = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    resolved_at = db.Column(db.DateTime)
    
    def __repr__(self):
        return f'<Alert {self.title}>'