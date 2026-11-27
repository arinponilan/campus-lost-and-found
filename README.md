# Campus Lost & Found

Aplikasi web untuk melaporkan barang hilang/temuan di kampus, mencari barang, dan mengajukan klaim yang diverifikasi admin.
Tugas 9 – CAK3EAB3 Komputasi Awan dan Terdistribusi.

- **Frontend:** HTML, CSS, JavaScript (fetch ke REST API) — folder `frontend/`
- **Backend:** Python Flask REST API — folder `backend/`
- **Tanpa database:** semua data di-hardcode sebagai list of dict di `backend/data.py` (hilang/reset saat server restart)

## Struktur folder

```
campus-lost-and-found/
├── backend/
│   ├── app.py            # REST API (CRUD User, Barang, Klaim) + menyajikan frontend
│   ├── data.py           # data hardcoded (JSON/dict)
│   └── requirements.txt
├── frontend/
│   ├── index.html        # Login, Beranda, Lapor Barang, Aktivitas Saya, Admin
│   ├── css/style.css
│   └── js/
│       ├── config.js     # alamat backend (API_BASE)
│       ├── api.js        # fungsi pemanggil API
│       └── app.js        # logika halaman
└── README.md
```

## Menjalankan di laptop

```bash
cd campus-lost-and-found
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python backend/app.py
```

Buka http://localhost:5000

> Di macOS port 5000 biasanya dipakai AirPlay Receiver. Jalankan di port lain:
> `PORT=5001 python backend/app.py` lalu buka http://localhost:5001

## Login dengan akun Google kampus

Hanya email kampus yang bisa masuk (default: `@student.telkomuniversity.ac.id` dan
`@telkomuniversity.ac.id`). Akun baru otomatis dibuat saat pertama kali login.

**Mode demo** (default, tanpa konfigurasi): cukup ketik email kampus di halaman login.
Akun contoh: `budi@student.telkomuniversity.ac.id`, admin: `admin.lostfound@telkomuniversity.ac.id`.

**Mengaktifkan Google Sign-In:**

1. Buka https://console.cloud.google.com → buat project.
2. *APIs & Services → OAuth consent screen* → isi nama aplikasi & email (tipe **External**).
3. *APIs & Services → Credentials → Create credentials → OAuth client ID* → tipe **Web application**.
4. Di **Authorized JavaScript origins** tambahkan alamat aplikasi, mis. `http://localhost:5001`
   (untuk server online Google mewajibkan **HTTPS**, kecuali `localhost`).
5. Salin **Client ID**, lalu jalankan server:

```bash
GOOGLE_CLIENT_ID="xxxx.apps.googleusercontent.com" \
ADMIN_EMAILS="emailkamu@student.telkomuniversity.ac.id" \
PORT=5001 python backend/app.py
```

| Variabel | Fungsi |
|---|---|
| `GOOGLE_CLIENT_ID` | Client ID OAuth. Jika diisi, login email biasa dimatikan dan wajib lewat Google |
| `ALLOWED_DOMAINS` | Domain email yang boleh masuk, pisah koma |
| `ADMIN_EMAILS` | Email yang otomatis jadi admin saat login, pisah koma |

## Entitas

| Entitas | Atribut |
|---|---|
| User | id, nama, nim, email, no_hp, role (mahasiswa/admin) |
| Barang | id, judul, kategori, deskripsi, lokasi, tanggal, tipe (hilang/ditemukan), status (tersedia/diklaim/dikembalikan), url_foto, id_pelapor |
| Klaim | id, id_barang, id_pengklaim, bukti_ciri, status (menunggu/disetujui/ditolak), tanggal_klaim |

## Daftar endpoint API

| Method | Endpoint | Fungsi | Entitas |
|---|---|---|---|
| GET | /api/config | Konfigurasi login (client ID, domain) | – |
| POST | /api/auth/google | Login Google (verifikasi ID token + domain kampus) | User |
| POST | /api/login | Login email (mode demo saja) | User |
| GET / POST | /api/users | Lihat semua / tambah user | User |
| GET / PUT / DELETE | /api/users/&lt;id&gt; | Detail / ubah / hapus user | User |
| GET | /api/users/&lt;id&gt;/activity | Aktivitas Saya (laporan + klaim) | User, Barang, Klaim |
| GET | /api/items?tipe=&kategori=&lokasi=&tanggal=&q= | Cari & filter barang | Barang, User |
| POST | /api/items | Lapor barang | Barang, User |
| GET / PUT / DELETE | /api/items/&lt;id&gt; | Detail / edit / hapus laporan (pelapor atau admin) | Barang, User |
| GET / POST | /api/claims | Lihat / ajukan klaim (barang jadi "diklaim") | Klaim, Barang, User |
| GET / PUT / DELETE | /api/claims/&lt;id&gt; | Detail / edit bukti / batalkan klaim yang menunggu | Klaim |
| POST | /api/claims/&lt;id&gt;/verify | Admin setujui/tolak (disetujui → barang "dikembalikan") | Klaim, Barang, User |
| GET | /api/categories | Daftar kategori | – |

## Deploy ke AWS EC2

Aplikasi dipasang di satu instance EC2 (free tier). Saat instance pertama menyala, script
[`deploy/ec2-user-data.sh`](deploy/ec2-user-data.sh) otomatis mengambil kode dari GitHub,
memasang dependensi, dan menjalankan aplikasi dengan **Gunicorn** sebagai service `systemd` di **port 80**.

### Langkah di AWS Console

1. Login ke AWS Console, pilih region (mis. **Asia Pacific (Singapore) ap-southeast-1**).
2. **EC2 → Launch instance**
   - **Name:** `campus-lost-and-found`
   - **AMI:** Amazon Linux 2023 (Free tier eligible)
   - **Instance type:** `t2.micro` / `t3.micro` (Free tier eligible)
   - **Key pair:** *Create new key pair* → simpan file `.pem` (untuk SSH)
   - **Network settings → Edit:** buat security group baru `campus-lf-sg` dengan inbound rule:
     - `SSH` port 22 — source **My IP**
     - `HTTP` port 80 — source **Anywhere (0.0.0.0/0)**
   - **Advanced details → User data:** tempel seluruh isi `deploy/ec2-user-data.sh`
3. **Launch instance**, tunggu status **Running** dan *Status check 2/2*, lalu tunggu ±2–3 menit lagi
   sampai script selesai.
4. Buka `http://<Public IPv4 address>` di browser (pakai **http**, bukan https).

### Mengecek & memperbarui

```bash
chmod 400 key.pem
ssh -i key.pem ec2-user@<PUBLIC_IP>
sudo systemctl status campus-lf          # status aplikasi
sudo journalctl -u campus-lf -f          # log aplikasi
sudo cat /var/log/cloud-init-output.log  # log proses instalasi user data
sudo bash /opt/campus-lost-and-found/deploy/update.sh   # ambil kode terbaru dari GitHub
```

Supaya IP publik tidak berubah saat instance di-stop/start, pasang **Elastic IP**
(EC2 → Elastic IPs → Allocate → Associate ke instance).

> **Catatan**
> - Data disimpan di memori (tanpa database), jadi data kembali ke awal setiap service restart.
>   Karena itu Gunicorn sengaja memakai **1 worker**.
> - Di EC2 aplikasi berjalan di **mode demo** (login dengan email kampus). Login Google butuh HTTPS + domain.
> - Matikan (**Stop**) instance saat tidak dipakai agar kuota free tier tidak habis.
