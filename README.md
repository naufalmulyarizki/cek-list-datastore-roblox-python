![preview1](https://r2.fivemanage.com/WX5Hv6yMgODTgG2WF6rml/images/backgroundgithub.png)

# 📦 Cek List DataStore Roblox — Python

Script Python sederhana untuk mengambil dan menampilkan semua **DataStore** dari sebuah game Roblox menggunakan **Roblox Open Cloud API**.

---

## 📖 Deskripsi

Script ini memanggil Roblox Open Cloud DataStores API (`/datastores/v1/universes/{universeId}/standard-datastores`) untuk:

- Menampilkan seluruh DataStore yang ada di game kamu di terminal.
- Mendukung **pagination otomatis** (menggunakan `nextPageCursor`) sehingga semua DataStore berhasil diambil meskipun jumlahnya banyak.
- Menyimpan hasil ke file **`datastores_result.json`** secara otomatis.

---

## ⚙️ Kebutuhan

| Kebutuhan        | Keterangan                          |
|-----------------|--------------------------------------|
| Python          | Versi 3.7 ke atas                    |
| Library         | `requests`                           |
| Roblox API Key  | Dibuat di Roblox Creator Hub         |
| Universe ID     | ID Universe game Roblox kamu         |

Instalasi dependency:

```bash
pip install requests
```

---

## 🚀 Cara Penggunaan

### 1. Dapatkan API Key dari Roblox Creator Hub

1. Buka [Roblox Creator Hub](https://create.roblox.com/credentials).
2. Klik **Create API Key**.
3. Pada bagian **Access Permissions**, tambahkan:
   - **Resource**: `DataStore`
   - **Operations**: centang `List` (dan operasi lain yang diperlukan).
4. Simpan API Key yang dihasilkan.

### 2. Dapatkan Universe ID Game

1. Buka game kamu di [Roblox Creator Hub](https://create.roblox.com/dashboard/creations).
2. Universe ID tertera di URL atau di halaman detail game.
   > ⚠️ Universe ID **berbeda** dengan Place ID. Pastikan kamu menggunakan Universe ID yang benar.

### 3. Isi Konfigurasi di Script

Buka `cekdatastore.py`, lalu isi bagian konfigurasi:

```python
API_KEY     = "ISI_API_KEY_KAMU_DI_SINI"
UNIVERSE_ID = 1234567890  # Ganti dengan Universe ID game kamu
```

> 🔐 **Rekomendasi Keamanan**: Jangan hardcode API Key langsung di script. Gunakan environment variable atau file `.env` agar API Key tidak ter-expose saat upload ke GitHub (lihat bagian [Keamanan](#-keamanan) di bawah).

### 4. Jalankan Script

```bash
python cekdatastore.py
```

### 5. Contoh Output

```
🔍 Mengambil semua DataStore untuk Universe ID: 9528087856

--------------------------------------------------
  📦 DataStore : PlayerData
     Dibuat    : 2024-01-15T10:22:34Z

  📦 DataStore : GameSettings
     Dibuat    : 2024-02-03T08:11:20Z

--------------------------------------------------

✅ Total DataStore ditemukan: 2
💾 Hasil disimpan ke: datastores_result.json
```

---

## 📂 Output File

Hasil daftar DataStore akan disimpan secara otomatis ke file `datastores_result.json` di direktori yang sama:

```json
[
  {
    "name": "PlayerData",
    "createdTime": "2024-01-15T10:22:34Z"
  },
  {
    "name": "GameSettings",
    "createdTime": "2024-02-03T08:11:20Z"
  }
]
```

---

## ❌ Error & Masalah Umum

| Kode Error | Penyebab | Solusi |
|-----------|----------|--------|
| **401 Unauthorized** | API Key tidak valid atau permission `List DataStores` belum diaktifkan | Periksa API Key dan pastikan permission sudah diaktifkan di Creator Hub |
| **403 Forbidden** | Akses ditolak karena API Key tidak memiliki izin yang cukup | Tambahkan permission yang diperlukan pada API Key di Creator Hub |
| **404 Not Found** | Universe ID tidak ditemukan atau salah | Periksa kembali Universe ID game kamu — pastikan bukan Place ID |
| **429 Too Many Requests** | Terlalu banyak request dalam waktu singkat (rate limit) | Tambahkan `time.sleep()` antar request atau kurangi frekuensi pemanggilan |
| **ConnectionError** | Tidak ada koneksi internet atau domain Roblox tidak dapat dicapai | Periksa koneksi internet kamu |

---

## 🔐 Keamanan

> ⚠️ **PENTING**: API Key yang ter-expose di repository publik dapat disalahgunakan oleh orang lain untuk mengakses atau memanipulasi data game kamu.

**Langkah yang direkomendasikan sebelum upload ke GitHub:**

1. Buat file `.env` di root project:
   ```
   ROBLOX_API_KEY=api_key_kamu_di_sini
   UNIVERSE_ID=1234567890
   ```

2. Install library `python-dotenv`:
   ```bash
   pip install python-dotenv
   ```

3. Ubah bagian konfigurasi di `cekdatastore.py`:
   ```python
   from dotenv import load_dotenv
   import os

   load_dotenv()

   API_KEY     = os.getenv("ROBLOX_API_KEY")
   UNIVERSE_ID = int(os.getenv("UNIVERSE_ID"))
   ```

4. Tambahkan `.env` ke file `.gitignore`:
   ```
   .env
   datastores_result.json
   ```

---

## 📄 Lisensi

Bebas digunakan untuk keperluan pribadi maupun edukasi.
