#!/bin/bash

sudo rsync -a --delete \
  --exclude venv --exclude .env --exclude __pycache__ \
  ~/IngServicios-uo295854-TrabajoIndividual/api/ /opt/servicedesk/api/
sudo chown -R servicedesk:servicedesk /opt/servicedesk
sudo systemctl restart servicedesk-api