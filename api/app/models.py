#api/app/models.py
#clases de la BBDD

# Las tablas ya existen (las crea db/schema.sql). Estas clases solo las
# describen, por eso los nombres deben coincidir con los del esquema.
#
# server_default: le dice a SQLAlchemy que esa columna tiene un valor por
# defecto en PostgreSQL. Sin él, SQLAlchemy enviaría NULL y fallaría el NOT NULL.

from app import db

class User(db.Model):
    """
    Definicion de la tabla 'users' de la BBDD
    """
    __tablename__ = "users" #nombre de la tabla en la bbdd
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100))
    email = db.Column(db.String(255), unique=True)
    
    def __repr__(self):
        return "<User[{}]: {}>".format(self.id, self.name)
    
class Incident(db.Model):
    """
    Definicion de la tabla 'incidents' de la BBDD
    """
    
    __tablename__ = "incidents" #nombre de la tabla en la bbdd
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200))
    description = db.Column(db.Text)
    priority = db.Column(db.String(20), server_default="medium")
    status = db.Column(db.String(20), server_default="open")
    created_by = db.Column(db.Integer, db.ForeignKey("users.id"))
    assigned_to = db.Column(db.Integer, db.ForeignKey("users.id"))
    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    updated_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now(), onupdate = db.func.now())
    
    def __repr__(self):
        return "<Incident[{}]: {}>".format(self.id, self.title)
    
class Comment(db.Model):
    """
    Definicion de la tabla 'comments' de la BBDD
    """
    
    __tablename__ = "comments" #nombre de la tabla en la bbdd
    
    id = db.Column(db.Integer, primary_key=True)
    incident_id = db.Column(db.Integer, db.ForeignKey("incidents.id"))
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"))
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime(timezone=True), server_default=db.func.now())
    
    def __repr__(self):
        return "<Comment[{}]: Incident{}>".format(self.id, self.incident_id)
