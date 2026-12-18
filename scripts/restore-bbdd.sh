#!/bin/bash
# Restaura la base de datos servicedesk a partir de una copia
# Uso: sudo restore-bbdd.sh /var/backups/servicedesk/servicedesk-AAAAMMDD-HHMM.dump

if [ -z "$1" ]; then
    echo "Uso: $0 fichero.dump"
    exit 1
fi

systemctl stop servicedesk-api
sudo -u postgres pg_restore --clean --if-exists -d servicedesk "$1"
systemctl start servicedesk-api
echo "Restauración terminada"