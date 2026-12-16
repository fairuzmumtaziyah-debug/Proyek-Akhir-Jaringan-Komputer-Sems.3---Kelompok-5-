"""
LAN Group Chat Message - SERVER (TCP)
Jalankan di laptop server:  python server.py
"""
import socket
import threading

HOST = "0.0.0.0"   # dengarkan di semua interface (LAN)
PORT = 5000

clients = {}                 # {username: socket}
lock = threading.Lock()      # melindungi dict clients dari akses bersamaan


def kirim(sock, teks):
    """Kirim satu baris pesan (diakhiri newline sebagai pemisah)."""
    try:
        sock.sendall((teks + "\n").encode("utf-8"))
    except OSError:
        pass


def broadcast(teks, kecuali=None):
    with lock:
        for nama, sock in list(clients.items()):
            if nama != kecuali:
                kirim(sock, teks)


def tangani_client(conn, addr):
    nama = None
    buffer = ""
    try:
        while True:
            data = conn.recv(1024)
            if not data:
                break  # client menutup koneksi
            buffer += data.decode("utf-8", errors="replace")

            # TCP = byte stream, jadi pisahkan pesan berdasarkan newline
            while "\n" in buffer:
                baris, buffer = buffer.split("\n", 1)
                baris = baris.strip()
                if not baris:
                    continue
                bagian = baris.split("|", 2)
                perintah = bagian[0]

                if perintah == "JOIN":
                    calon = bagian[1].strip() if len(bagian) > 1 else ""
                    with lock:
                        ada = calon in clients
                    if not calon or ada:
                        kirim(conn, "ERR|Username kosong atau sudah dipakai")
                        continue
                    nama = calon
                    with lock:
                        clients[nama] = conn
                    kirim(conn, f"INFO|Selamat datang, {nama}! Ketik /help untuk bantuan.")
                    broadcast(f"INFO|{nama} bergabung ke chat", kecuali=nama)
                    print(f"[+] {nama} terhubung dari {addr[0]}:{addr[1]}")

                elif nama is None:
                    kirim(conn, "ERR|Kirim JOIN terlebih dahulu")

                elif perintah == "MSG" and len(bagian) > 1:
                    broadcast(f"MSG|{nama}|{bagian[1]}")

                elif perintah == "PM" and len(bagian) > 2:
                    tujuan, isi = bagian[1], bagian[2]
                    with lock:
                        target = clients.get(tujuan)
                    if target:
                        kirim(target, f"PM|{nama}|{isi}")
                        kirim(conn, f"INFO|(PM ke {tujuan}) {isi}")
                    else:
                        kirim(conn, f"ERR|User '{tujuan}' tidak ditemukan")

                elif perintah == "LIST":
                    with lock:
                        daftar = ", ".join(clients.keys())
                    kirim(conn, f"INFO|User online: {daftar}")

                elif perintah == "QUIT":
                    break
    except (ConnectionResetError, OSError):
        pass  # client putus mendadak (mis. kabel dicabut)
    finally:
        if nama:
            with lock:
                clients.pop(nama, None)
            broadcast(f"INFO|{nama} keluar dari chat")
            print(f"[-] {nama} terputus")
        conn.close()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server.bind((HOST, PORT))
    server.listen()
    print(f"Server berjalan di port {PORT}. Menunggu client...")

    try:
        while True:
            conn, addr = server.accept()
            threading.Thread(target=tangani_client, args=(conn, addr), daemon=True).start()
    except KeyboardInterrupt:
        print("\nServer dihentikan.")
    finally:
        server.close()


if __name__ == "__main__":
    main()