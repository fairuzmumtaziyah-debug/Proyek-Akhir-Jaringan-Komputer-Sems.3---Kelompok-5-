# LAN Group Chat – TCP Socket Multi-Client

Aplikasi **LAN Group Chat** merupakan aplikasi komunikasi berbasis teks yang memungkinkan beberapa pengguna saling bertukar pesan melalui jaringan Local Area Network (LAN). Aplikasi ini dikembangkan menggunakan bahasa pemrograman Python dengan menerapkan konsep Socket Programming dan protokol TCP (Transmission Control Protocol).

Project ini dibuat untuk memenuhi tugas Ujian Akhir Semester mata kuliah **Jaringan Komputer**.

## 📌 Fitur Aplikasi

- **Multi-Client Connection** – Mendukung beberapa client yang terhubung ke satu server secara bersamaan.
- **Broadcast Message** – Mengirim pesan kepada seluruh pengguna yang sedang terhubung.
- **Private Message** – Mengirim pesan pribadi kepada pengguna tertentu.
- **Online User List** – Melihat daftar pengguna yang sedang online.
- **Join & Leave Notification** – Memberikan informasi ketika pengguna bergabung atau keluar dari chat.
- **Concurrent Communication** – Menggunakan multithreading untuk menangani komunikasi beberapa client.

## 🛠️ Teknologi yang Digunakan

- Python 3
- Socket Programming
- TCP (Transmission Control Protocol)
- Threading
- Local Area Network (LAN)

## 📁 Struktur Project

```text
LAN-Group-Chat/
│
├── Server.py    # Program utama server
├── Client.py    # Program client
└── README.md    # Dokumentasi project
```

## ⚙️ Persyaratan

Sebelum menjalankan aplikasi, pastikan:

1. Python 3 sudah terinstal pada setiap komputer.
2. Komputer server dan client terhubung dalam jaringan LAN yang sama.
3. Port `5000` dapat digunakan untuk komunikasi TCP.
4. Firewall mengizinkan koneksi melalui port tersebut.

## 🚀 Cara Menjalankan Aplikasi

### 1. Menjalankan Server

Jalankan program berikut pada komputer yang bertindak sebagai server:

```bash
python Server.py
```

Server akan berjalan pada port `5000` dan menunggu koneksi dari client.

### 2. Mengetahui IP Address Server

Pada komputer server, buka terminal atau Command Prompt dan jalankan:

**Windows:**
```bash
ipconfig
```

Cari alamat IPv4 pada adapter jaringan LAN yang digunakan.

Contoh IP Address Server:

```text
192.168.1.10
```

### 3. Menjalankan Client

Pada komputer client, jalankan perintah berikut:

```bash
python Client.py 192.168.1.10
```

Ganti `192.168.1.10` dengan IP Address komputer server yang sebenarnya.

Setelah berhasil terhubung, masukkan username untuk mulai menggunakan aplikasi.

Client lainnya dapat melakukan langkah yang sama menggunakan IP server tersebut.

## 💬 Perintah yang Tersedia

| Perintah | Fungsi |
|---|---|
| `Halo semuanya!` | Mengirim pesan ke seluruh pengguna |
| `/pm nama pesan` | Mengirim pesan pribadi |
| `/list` | Melihat daftar pengguna online |
| `/help` | Menampilkan bantuan |
| `/quit` | Keluar dari aplikasi |

**Contoh penggunaan:**

Mengirim pesan umum:
```text
Halo, selamat datang!
```

Mengirim pesan pribadi:
```text
/pm Rehanaya Hai, apa kabar?
```

Melihat pengguna online:
```text
/list
```

Keluar dari aplikasi:
```text
/quit
```

## 🌐 Arsitektur Komunikasi

Aplikasi menggunakan arsitektur **Client-Server** dengan protokol TCP.

- **Server:** Menerima koneksi, mengelola pengguna, dan meneruskan pesan.
- **Client:** Mengirim serta menerima pesan melalui server.
- **TCP Socket:** Menyediakan komunikasi yang andal dan berorientasi koneksi.
- **Multithreading:** Memungkinkan server menangani beberapa client secara bersamaan.

Setiap client terhubung ke server menggunakan IP Address dan port `5000`. Server kemudian meneruskan pesan sesuai dengan jenis komunikasi yang digunakan, yaitu broadcast atau private message.

## 🧪 Pengujian

Pengujian aplikasi dilakukan dengan beberapa skenario:

1. Menghubungkan client ke server.
2. Menghubungkan beberapa client secara bersamaan.
3. Mengirim pesan broadcast.
4. Mengirim pesan private.
5. Melihat daftar pengguna online.
6. Menguji proses keluar dari aplikasi.

Pengujian jaringan dilakukan menggunakan perangkat yang terhubung melalui jaringan LAN.

## 👥 Anggota Kelompok

**Kelompok 5 – S1 Informatika**  
Fakultas Ilmu Komputer  
Universitas Pembangunan Nasional Veteran Jakarta

| No. | Nama | NIM |
|---|---|---|
| 1 | Adiva Chaerena | 2510511115 |
| 2 | Fairuz Mumtaziyah Gornea | 2510511132 |
| 3 | Muthia Aghnia Kurdi | 2510511116 |
| 4 | Rehanaya Syahfitri | 2510511107 |

## 📚 Mata Kuliah

**Jaringan Komputer**  
Dosen Pengampu: Nurhuda Maulana, S.T., M.T.

---

*Project Ujian Akhir Semester – 2026*  
*LAN Group Chat Based on TCP Socket Programming*
