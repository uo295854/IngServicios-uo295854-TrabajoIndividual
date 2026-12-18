import time
from flask import Response, g, jsonify, request
from prometheus_client import Counter, Gauge, Histogram, generate_latest
from sqlalchemy import text
from . import db

# Métricas propias de la aplicación
PETICIONES = Counter("servicedesk_http_requests_total", "Peticiones HTTP atendidas",
                     ["method", "endpoint", "status"])

LATENCIA = Histogram("servicedesk_http_request_duration_seconds", "Tiempo de respuesta en segundos",
                     ["endpoint"])

BD_DISPONIBLE = Gauge("servicedesk_database_up", "1 si la base de datos responde, 0 si no")


def bd_disponible():
    """Retorna True si PostgreSQL responde a una consulta mínima"""
    try:
        db.session.execute(text("SELECT 1"))
        return True
    except Exception:
        db.session.rollback()
        return False
    
def registrar(app):
    """
    Añade a la aplicación las métricas y las rutas /metrics y /health
    """
    
    @app.before_request
    def empezar():
        g.inicio = time.time()
        
    @app.after_request
    def contar(respuesta):
        ruta = str(request.url_rule)
        PETICIONES.labels(request.method, ruta, respuesta.status_code).inc()
        LATENCIA.labels(ruta).observe(time.time() - g.inicio)
        return respuesta
    
    @app.route("/metrics")
    def metrics():
        BD_DISPONIBLE.set(bd_disponible())
        return Response(generate_latest(), mimetype="text/plain")

    @app.route("/health")
    def health():
        if bd_disponible():
            return jsonify({"status": "ok", "database": "ok"})
        return jsonify({"status": "error", "database": "error"}), 503    
    