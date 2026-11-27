"""
Data hardcoded (tanpa database) untuk Campus Lost & Found.
Semua data disimpan sebagai list of dict dan hidup di memori selama server berjalan.
Jika server di-restart, data kembali ke kondisi awal di bawah ini.
"""

users = [
    {"id": 1, "nama": "Admin Lost & Found", "nim": "-", "email": "admin.lostfound@telkomuniversity.ac.id",
     "no_hp": "081200000000", "role": "admin", "foto": ""},
    {"id": 2, "nama": "Budi Santoso", "nim": "1030124001", "email": "budi@student.telkomuniversity.ac.id",
     "no_hp": "081211112222", "role": "mahasiswa", "foto": ""},
    {"id": 3, "nama": "Siti Aminah", "nim": "1030124002", "email": "siti@student.telkomuniversity.ac.id",
     "no_hp": "081233334444", "role": "mahasiswa", "foto": ""},
    {"id": 4, "nama": "Rizky Pratama", "nim": "1030124003", "email": "rizky@student.telkomuniversity.ac.id",
     "no_hp": "081255556666", "role": "mahasiswa", "foto": ""},
]

items = [
    {"id": 1, "judul": "KTM a.n. Andi", "kategori": "Kartu/Dokumen",
     "deskripsi": "KTM warna merah, ditemukan di meja kantin.", "lokasi": "Kantin Utama",
     "tanggal": "2026-11-20", "tipe": "ditemukan", "status": "tersedia",
     "url_foto": "img/ktm.svg", "id_pelapor": 2},
    {"id": 2, "judul": "Dompet Kulit Coklat", "kategori": "Dompet/Tas",
     "deskripsi": "Dompet kulit coklat, ada stiker kucing di dalamnya.", "lokasi": "Gedung A Lt. 3",
     "tanggal": "2026-11-21", "tipe": "hilang", "status": "tersedia",
     "url_foto": "img/dompet.svg", "id_pelapor": 3},
    {"id": 3, "judul": "Charger Laptop Lenovo", "kategori": "Elektronik",
     "deskripsi": "Charger 65W ujung bulat, kabel ada lakban hitam.", "lokasi": "Perpustakaan",
     "tanggal": "2026-11-22", "tipe": "ditemukan", "status": "diklaim",
     "url_foto": "img/charger.svg", "id_pelapor": 4},
    {"id": 4, "judul": "Botol Minum Biru", "kategori": "Lainnya",
     "deskripsi": "Tumbler biru 750ml merek Tupperware.", "lokasi": "Lapangan Basket",
     "tanggal": "2026-11-18", "tipe": "ditemukan", "status": "dikembalikan",
     "url_foto": "img/tumbler.svg", "id_pelapor": 2},
    {"id": 5, "judul": "Kunci Motor Honda", "kategori": "Kunci",
     "deskripsi": "Kunci motor gantungan oranye, ada kunci kecil warna emas.", "lokasi": "Parkiran Motor TULT",
     "tanggal": "2026-11-24", "tipe": "hilang", "status": "tersedia",
     "url_foto": "img/kunci.svg", "id_pelapor": 4},
    {"id": 6, "judul": "Hoodie Abu-abu", "kategori": "Pakaian",
     "deskripsi": "Hoodie abu-abu ukuran L, tertinggal di rak sepatu.", "lokasi": "Masjid Syamsul Ulum",
     "tanggal": "2026-11-23", "tipe": "ditemukan", "status": "tersedia",
     "url_foto": "img/hoodie.svg", "id_pelapor": 3},
    {"id": 7, "judul": "Earphone TWS Putih", "kategori": "Elektronik",
     "deskripsi": "Case earphone putih, salah satu earbud masih di luar case.", "lokasi": "Gedung Kuliah Umum",
     "tanggal": "2026-11-25", "tipe": "hilang", "status": "tersedia",
     "url_foto": "img/earphone.svg", "id_pelapor": 2},
    {"id": 8, "judul": "Ransel Navy", "kategori": "Dompet/Tas",
     "deskripsi": "Ransel biru navy resleting oranye, isi buku catatan.", "lokasi": "Kantin Utama",
     "tanggal": "2026-11-19", "tipe": "ditemukan", "status": "tersedia",
     "url_foto": "img/ransel.svg", "id_pelapor": 4},
]

claims = [
    {"id": 1, "id_barang": 3, "id_pengklaim": 3,
     "bukti_ciri": "Kabelnya saya lakban hitam di dekat colokan karena pernah sobek.",
     "status": "menunggu", "tanggal_klaim": "2026-11-23"},
    {"id": 2, "id_barang": 4, "id_pengklaim": 4,
     "bukti_ciri": "Ada goresan nama 'RZ' di bagian bawah botol.",
     "status": "disetujui", "tanggal_klaim": "2026-11-19"},
]

KATEGORI = ["Kartu/Dokumen", "Dompet/Tas", "Elektronik", "Kunci", "Pakaian", "Lainnya"]
