#!/bin/bash
# User data EC2 (Amazon Linux 2023): dijalankan otomatis SEKALI saat instance pertama kali menyala.
# Mengambil kode dari GitHub, memasang dependensi, lalu menjalankan aplikasi sebagai service di port 80.
# Log proses ini bisa dicek di instance: sudo cat /var/log/cloud-init-output.log
set -euxo pipefail

REPO_URL="https://github.com/shakiraBilqis/campus-lost-and-found.git"
APP_DIR="/opt/campus-lost-and-found"

dnf install -y git python3 python3-pip

git clone "$REPO_URL" "$APP_DIR"
python3 -m venv "$APP_DIR/.venv"
"$APP_DIR/.venv/bin/pip" install --upgrade pip
"$APP_DIR/.venv/bin/pip" install -r "$APP_DIR/backend/requirements.txt"

# Service systemd: otomatis jalan lagi kalau crash atau instance di-reboot.
# Gunicorn HARUS 1 worker: data disimpan di memori, jadi beberapa worker = data berbeda-beda.
cat > /etc/systemd/system/campus-lf.service <<UNIT
[Unit]
Description=Campus Lost & Found (Flask + Gunicorn)
After=network-online.target
Wants=network-online.target

[Service]
WorkingDirectory=$APP_DIR/backend
ExecStart=$APP_DIR/.venv/bin/gunicorn --workers 1 --threads 4 --bind 0.0.0.0:80 --access-logfile - app:app
Restart=always
# Isi jika ingin mengaktifkan login Google / admin otomatis:
# Environment=GOOGLE_CLIENT_ID=xxxx.apps.googleusercontent.com
# Environment=ADMIN_EMAILS=nama@student.telkomuniversity.ac.id

[Install]
WantedBy=multi-user.target
UNIT

systemctl daemon-reload
systemctl enable --now campus-lf
