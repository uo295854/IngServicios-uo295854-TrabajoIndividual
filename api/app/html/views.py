import requests
from flask import render_template, redirect, url_for, request, current_app
from . import html

# Este blueprint NO accede a la base de datos: todas las operaciones
# se hacen llamando a la API REST mediante peticiones HTTP.


def api(ruta):
    """Construye la URL completa de la API, p.ej. api("/incidents")"""
    return current_app.config["API_URL"] + ruta


def error(respuesta):
    """Devuelve al navegador el error que ha dado la API"""
    return respuesta.text, respuesta.status_code


@html.route("/incidents")
def tabla_incidencias():
    """
    Obtiene la lista de incidencias de la API y la devuelve en una tabla HTML.
    """
    r = requests.get(api("/incidents"))
    return render_template("tabla_incidencias.html", incidencias=r.json())


@html.route("/incidents/<int:id>")
def ver_incidencia(id):
    """
    Muestra una incidencia con sus comentarios, un formulario para cambiar
    su estado y otro para añadir un comentario.
    """
    r = requests.get(api("/incidents/{}".format(id)))
    if r.status_code != 200:
        return error(r)
    rc = requests.get(api("/incidents/{}/comments".format(id)))
    return render_template("ver_incidencia.html",
                           incidencia=r.json(), comentarios=rc.json())


@html.route("/new_incident")
def nueva_incidencia():
    """
    Muestra el formulario para crear una incidencia.
    """
    return render_template("nueva_incidencia.html")


@html.route("/new_incident", methods=["POST"])
def crear_incidencia():
    """
    Recibe el formulario de nueva incidencia y la crea mediante la API.
    """
    datos = {"title": request.form.get("title"),
             "description": request.form.get("description"),
             "priority": request.form.get("priority"),
             "created_by": int(request.form.get("created_by", "0"))}
    r = requests.post(api("/incidents"), json=datos)
    if r.status_code != 201:
        return error(r)
    return redirect(url_for("html.ver_incidencia", id=r.json()["id"]))


@html.route("/incidents/<int:id>/status", methods=["POST"])
def cambiar_estado(id):
    """
    Recibe el formulario de cambio de estado y lo modifica mediante la API.
    """
    datos = {"status": request.form.get("status")}
    r = requests.put(api("/incidents/{}".format(id)), json=datos)
    if r.status_code != 200:
        return error(r)
    return redirect(url_for("html.ver_incidencia", id=id))


@html.route("/incidents/<int:id>/comments", methods=["POST"])
def anadir_comentario(id):
    """
    Recibe el formulario de nuevo comentario y lo crea mediante la API.
    """
    datos = {"user_id": int(request.form.get("user_id", "0")),
             "comment": request.form.get("comment")}
    r = requests.post(api("/incidents/{}/comments".format(id)), json=datos)
    if r.status_code != 201:
        return error(r)
    return redirect(url_for("html.ver_incidencia", id=id))

@html.route("incidents/<int:id>", methods=["POST"])
def borrar_incidencia(id):
    """
    Borra la incidencia mediante la API y vuelve a la lista de incidencias
    """
    
    r=requests.delete(api("/incidents/{}".format(id)))
    if r.status_code != 204:
        return error(r)
    return redirect(url_for("html.tabla_incidencias"))