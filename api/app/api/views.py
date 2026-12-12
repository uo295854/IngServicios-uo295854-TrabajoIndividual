#api/app/api/views.py
#declara las rutas de la web

from flask import request, abort, jsonify
from .. import db
from . import api
from ..models import User, Incident, Comment

# Valores permitidos (los mismos que los CHECK de schema.sql)
PRIORIDADES = ["low", "medium", "high", "critical"]
ESTADOS = ["open", "in_progress", "resolved", "closed"]


def incidencia_dict(incidencia):
    """Convierte una incidencia en un diccionario para devolverlo con jsonify"""
    return {"id": incidencia.id,
            "title": incidencia.title,
            "description": incidencia.description,
            "priority": incidencia.priority,
            "status": incidencia.status,
            "created_by": incidencia.created_by,
            "assigned_to": incidencia.assigned_to,
            "created_at": incidencia.created_at,
            "updated_at": incidencia.updated_at}


def comentario_dict(comentario):
    """Convierte un comentario en un diccionario para devolverlo con jsonify"""
    return {"id": comentario.id,
            "incident_id": comentario.incident_id,
            "user_id": comentario.user_id,
            "comment": comentario.comment,
            "created_at": comentario.created_at}


def comprobar_usuario(user_id, campo):
    """Aborta con 422 si user_id no es un entero o no existe ese usuario"""
    if not isinstance(user_id, int) or isinstance(user_id, bool):
        abort(422, "{} debe ser un número entero".format(campo))
    if db.session.get(User, user_id) is None:
        abort(422, "No existe el usuario indicado en {}".format(campo))


# ---------------------------------------------------------------------
# Incidencias
# ---------------------------------------------------------------------

@api.route("/incidents", methods=["GET"])
def get_incidents():
    """
    Retorna JSON con la lista de todas las incidencias
    """
    incidencias = Incident.query.order_by(Incident.id).all()
    lista = [incidencia_dict(incidencia) for incidencia in incidencias]
    return jsonify(lista)


@api.route("/incidents/<int:id>", methods=["GET"])
def get_incident(id):
    """
    Retorna JSON con la incidencia cuyo id recibe como parámetro
    o un error 404 si no la encuentra.
    """
    incidencia = Incident.query.get_or_404(id)
    return jsonify(incidencia_dict(incidencia))


@api.route("/incidents", methods=["POST"])
def new_incident():
    """
    Crea en la base de datos una incidencia cuyos datos recibe en JSON.
    Retorna el JSON con la incidencia creada, para que el cliente
    pueda conocer su id.
    """
    # Comprobamos que hemos recibido JSON como parte del POST
    if not request.json:
        abort(422, "No se ha enviado JSON")
    # Campos obligatorios
    title = request.json.get("title")
    created_by = request.json.get("created_by")
    if not title:
        abort(422, "El JSON no incluye el campo 'title'")
    if created_by is None:
        abort(422, "El JSON no incluye el campo 'created_by'")
    comprobar_usuario(created_by, "created_by")
    # Campos opcionales. Si no vienen, prioridad 'medium' y estado 'open'
    description = request.json.get("description")
    priority = request.json.get("priority", "medium")
    status = request.json.get("status", "open")
    assigned_to = request.json.get("assigned_to")
    if priority not in PRIORIDADES:
        abort(422, "Prioridad no válida")
    if status not in ESTADOS:
        abort(422, "Estado no válido")
    if assigned_to is not None:
        comprobar_usuario(assigned_to, "assigned_to")
    # Creamos la nueva incidencia con esos datos
    incidencia = Incident(title=title, description=description,
                          priority=priority, status=status,
                          created_by=created_by, assigned_to=assigned_to)
    db.session.add(incidencia)
    db.session.commit()
    # Retornamos el JSON con la incidencia creada (201 Created)
    return jsonify(incidencia_dict(incidencia)), 201


@api.route("/incidents/<int:id>", methods=["PUT"])
def edit_incident(id):
    """
    Modifica en la base de datos la incidencia cuyo id recibe como parámetro.
    Retorna el JSON con la incidencia tras la modificación
    """
    # Obtenemos la incidencia a partir de su ID (404 si no existe)
    incidencia = Incident.query.get_or_404(id)
    # Comprobamos que hemos recibido JSON como parte del PUT
    if not request.json:
        abort(422, "No se ha enviado JSON")
    # Intentamos extraer campos del JSON (si no están presentes
    # la extracción retornará None)
    title = request.json.get("title")
    description = request.json.get("description")
    priority = request.json.get("priority")
    status = request.json.get("status")
    assigned_to = request.json.get("assigned_to")
    # Comprobamos que los valores recibidos son válidos
    if priority and priority not in PRIORIDADES:
        abort(422, "Prioridad no válida")
    if status and status not in ESTADOS:
        abort(422, "Estado no válido")
    if assigned_to is not None:
        comprobar_usuario(assigned_to, "assigned_to")
    # Usamos los campos que estén presentes para actualizar la incidencia
    if title:
        incidencia.title = title
    if description:
        incidencia.description = description
    if priority:
        incidencia.priority = priority
    if status:
        incidencia.status = status
    if assigned_to is not None:
        incidencia.assigned_to = assigned_to
    # Si hemos cambiado algo, hacemos el commit para guardarlo
    # (updated_at se actualiza solo gracias al onupdate del modelo)
    if title or description or priority or status or assigned_to is not None:
        db.session.commit()
    # Y retornamos el JSON con los nuevos datos
    return jsonify(incidencia_dict(incidencia))


@api.route("/incidents/<int:id>", methods=["DELETE"])
def delete_incident(id):
    """
    Elimina de la base de datos la incidencia cuyo id recibe como parámetro.
    Sus comentarios los borra PostgreSQL (ON DELETE CASCADE).
    """
    incidencia = Incident.query.get_or_404(id)
    db.session.delete(incidencia)
    db.session.commit()
    # No hay nada que retornar: código 204 "No content"
    return ('', 204)


# ---------------------------------------------------------------------
# Comentarios de una incidencia
# ---------------------------------------------------------------------

@api.route("/incidents/<int:id>/comments", methods=["GET"])
def get_comments(id):
    """
    Retorna JSON con la lista de comentarios de la incidencia cuyo id
    recibe como parámetro, o un error 404 si la incidencia no existe.
    """
    Incident.query.get_or_404(id)
    comentarios = Comment.query.filter_by(incident_id=id).order_by(Comment.created_at).all()
    lista = [comentario_dict(comentario) for comentario in comentarios]
    return jsonify(lista)


@api.route("/incidents/<int:id>/comments", methods=["POST"])
def new_comment(id):
    """
    Añade un comentario a la incidencia cuyo id recibe como parámetro.
    Retorna el JSON con el comentario creado.
    """
    Incident.query.get_or_404(id)
    # Comprobamos que hemos recibido JSON como parte del POST
    if not request.json:
        abort(422, "No se ha enviado JSON")
    # Ambos campos son obligatorios
    user_id = request.json.get("user_id")
    texto = request.json.get("comment")
    if user_id is None:
        abort(422, "El JSON no incluye el campo 'user_id'")
    if not texto:
        abort(422, "El JSON no incluye el campo 'comment'")
    comprobar_usuario(user_id, "user_id")
    # Creamos el comentario
    comentario = Comment(incident_id=id, user_id=user_id, comment=texto)
    db.session.add(comentario)
    db.session.commit()
    # Retornamos el JSON con el comentario creado (201 Created)
    return jsonify(comentario_dict(comentario)), 201