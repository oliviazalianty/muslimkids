MUSLIM KIDS V4 - Islamic Kids Learning Adventure

MENJALANKAN DI WINDOWS:
1. Ekstrak ZIP.
2. Buka folder MUSLIM_KIDS_V4 di VS Code.
3. Buka Terminal.
4. Jalankan:
   python -m venv venv
   venv\Scripts\activate
   python -m pip install -r requirements.txt
   python app.py
5. Buka http://127.0.0.1:5000

PUBLIKASI:
Folder ini sudah memiliki vercel.json sebagai konfigurasi awal Flask di Vercel.
Upload ke GitHub lalu impor repository di Vercel. Atur SECRET_KEY sebagai Environment Variable.
Catatan: login saat ini hanya profil nama berbasis session untuk prototipe, bukan sistem akun produksi.

KONTEN:
25 nabi dengan ringkasan pengantar dan pelajaran. Ini belum merupakan biografi lengkap.
Doa pilihan disertai Arab, transliterasi, dan arti. Verifikasi teks agama dengan guru/ustaz sebelum dipublikasikan.
Audio menggunakan fitur suara browser (text-to-speech), bukan rekaman qari.
