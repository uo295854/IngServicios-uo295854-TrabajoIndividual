#!/bin/bash

ip="https://156.35.165.6/api"
certificado="--cacert /etc/ssl/certs/servicedesk.crt"

#PRUEBA FUNCIONAL 1: CREAR UNA INCIDENCIA
echo
echo "PF1 : Crear una incidencia"
echo "Resultado esperado: 201 y el JSON con su id"

respuesta=$(curl $certificado -i -X POST $ip/incidents -H "Content-Type: application/json" -d '{"title": "Prueba F1", "description": "Creada en las pruebas", "created_by": 1, "priority": "high"}')

echo "$respuesta"

#tenemos que sacar el ID de la respuesta para poder hacer el resto de pruebas
id_incidencia=$(echo "$respuesta" | grep -o '"id": *[0-9]*' | grep -o '[0-9]*')
echo "Incidencia creada con id $id_incidencia"

#PRUEBA FUNCIONAL 2: CONSULTAR UNA INCIDENCIA
echo
echo "PF2 : Consultar una incidencia"
echo "Resultado esperado: 200 y el JSON con los datos de la incidencia"
curl $certificado -i -X GET $ip/incidents/$id_incidencia

#PRUEBA FUNCIONAL 3: MODIFICAR UNA INCIDENCIA (CAMBIAR SU ESTADO)
echo
echo "PF3 : Modificar una incidencia"
curl $certificado -i -X PUT $ip/incidents/$id_incidencia -H "Content-Type: application/json" -d '{"status": "in_progress", "assigned_to": 2}'
curl $certificado -i -X GET $ip/incidents/$id_incidencia

#PRUEBA FUNCIONAL 5: AÑADIR UN COMENTARIO (desordenado porque primero añadimos el comentario y luego borramos la incidencia)
echo
echo "PF5 : añadir un comentario"
curl $certificado -i -X POST $ip/incidents/$id_incidencia/comments -H "Content-Type: application/json" -d '{"user_id": 3, "comment": "Comentario de prueba"}'
curl $certificado -i -X GET $ip/incidents/$id_incidencia/comments

#PRUEBA FUNCIONAL 4: ELIMINAR UNA INCIDENCIA
echo
echo "PF4 : Eliminar una incidencia"
curl $certificado -i -X DELETE $ip/incidents/$id_incidencia
curl $certificado -i -X GET $ip/incidents/$id_incidencia