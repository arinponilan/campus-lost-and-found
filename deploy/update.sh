#!/bin/bash
# Jalankan DI DALAM instance EC2 untuk mengambil kode terbaru dari GitHub:
#   sudo bash /opt/campus-lost-and-found/deploy/update.sh
set -euxo pipefail
cd /opt/campus-lost-and-found
git pull
.venv/bin/pip install -r backend/requirements.txt
systemctl restart campus-lf
systemctl --no-pager status campus-lf | head -5
