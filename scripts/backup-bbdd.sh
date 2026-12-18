#!/bin/bash
#copia de seguridad de la bbdd servicedesk

backups_dir="/var/backups/servicedesk"
fichero_salida="$backups_dir/servicedesk-$(date +%Ym%d-%H%M).dump"

pg_dump -Fc servicedesk > "$fichero_salida"

#comprobamos que el fichero se puede leer
if ! pg_restore --list "$fichero_salida" > /dev/null; then
    echo "ERROR: copia no válida $fichero_salida"
    exit 1
fi

#borramos las copias de mas de 14 dias
find "$backups_dir" -name "*.dump" -mtime +14 -delete

echo "Copia correcta: $fichero_salida"