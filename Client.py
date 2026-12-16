"""
LAN Group Chat - CLIENT (TCP)
Jalankan:  python client.py <IP_SERVER>
Contoh:    python client.py 192.168.1.10
"""
import socket
import sys
import threading

PORT = 5000

BANTUAN = """Perintah:
  <teks>            kirim pesan ke semua
  /pm nama pesan    pesan privat
  /list             daftar user online
  /quit             keluar
"""


def terima(sock):
    """Thread penerima: baca pesan dari server dan tampilkan."""
    buffer = ""
    try:
        while True:
            data = sock.recv(1024)
            if not data:
                break
            buffer += data.decode("utf-8", errors="replace")
            while "\n" in buffer:
                baris, buffer = buffer.split("\n", 1)
                bagian = baris.split("|", 2)
                if bagian[0] == "MSG":
                    print(f"\r[{bagian[1]}] {bagian[2]}")
                elif bagian[0] == "PM":
                    print(f"\r[PM dari {bagian[1]}] {bagian[2]}")
                elif bagian[0] == "INFO":
                    print(f"\r* {bagian[1]}")
                elif bagian[0] == "ERR":
                    print(f"\r! {bagian[1]}")
    except OSError:
        pass
    print("\nKoneksi ke server terputus.")
    sys.exit(0)


def kirim(sock, teks):
    sock.sendall((teks + "\n").encode("utf-8"))


def main():
    if len(sys.argv) < 2:
        print("Pemakaian: python client.py <IP_SERVER>")
        return
    ip = sys.argv[1]

    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        sock.connect((ip, PORT))
    except OSError as e:
        print(f"Gagal terhubung ke {ip}:{PORT} -> {e}")
        return

    nama = input("Username: ").strip()
    kirim(sock, f"JOIN|{nama}")
    print(BANTUAN)

    threading.Thread(target=terima, args=(sock,), daemon=True).start()

    try:
        while True:
            teks = input()
            if not teks:
                continue
            if teks == "/quit":
                kirim(sock, "QUIT")
                break
            elif teks == "/list":
                kirim(sock, "LIST")
            elif teks == "/help":
                print(BANTUAN)
            elif teks.startswith("/pm "):
                bagian = teks.split(" ", 2)
                if len(bagian) < 3:
                    print("Format: /pm nama pesan")
                else:
                    kirim(sock, f"PM|{bagian[1]}|{bagian[2]}")
            else:
                kirim(sock, f"MSG|{teks}")
    except (KeyboardInterrupt, EOFError):
        pass
    finally:
        sock.close()


if __name__ == "__main__":
    main()