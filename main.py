from datetime import datetime

# ==================== STRUKTUR DATA ====================
daftar_akun = {
    "101": "Kas",
    "102": "Piutang Usaha",
    "103": "Perlengkapan",
    "104": "Peralatan",
    "201": "Utang Usaha",
    "301": "Modal Pemilik",
    "302": "Prive",
    "401": "Pendapatan Jasa",
    "501": "Beban Gaji",
    "502": "Beban Sewa",
    "503": "Beban Listrik",
}

jurnal = [
    {"tanggal": "2026-01-01", "keterangan": "Setoran modal awal",
     "debit": "101", "kredit": "301", "nominal": 20000000},
]


# ==================== MODUL AKUN ====================
def validasi_kode(kode):
    """True jika kode terdiri dari 3 angka dan diawali 1-5."""
    return len(kode) == 3 and kode.isdecimal() and kode[0] in "12345"


def akun_ada(kode):
    """True jika kode akun sudah terdaftar."""
    return kode in daftar_akun


def saldo_normal(kode):
    """Aset, Beban, dan Prive bersaldo normal debit; lainnya kredit."""
    if kode[0] in "15" or kode == "302":
        return "debit"
    return "kredit"


def tampilkan_daftar_akun():
    print("\n=== DAFTAR AKUN ===")
    print(f"{'Kode':<6}{'Nama Akun':<25}Saldo Normal")
    for kode in sorted(daftar_akun):
        print(f"{kode:<6}{daftar_akun[kode]:<25}{saldo_normal(kode).title()}")


def tambah_akun():
    print("\n=== TAMBAH AKUN ===")
    print("Digit awal: 1=Aset, 2=Utang, 3=Modal, 4=Pendapatan, 5=Beban")
    kode = input("Kode akun (3 angka): ").strip()
    if not validasi_kode(kode):
        print("Gagal: kode harus 3 angka dan diawali 1-5.")
        return
    if akun_ada(kode):
        print(f"Gagal: kode {kode} sudah dipakai ({daftar_akun[kode]}).")
        return
    nama = input("Nama akun: ").strip()
    if not nama:
        print("Gagal: nama akun tidak boleh kosong.")
        return
    daftar_akun[kode] = nama
    print(f"Akun {kode} - {nama} berhasil ditambahkan.")


# ==================== MODUL JURNAL ====================
def format_rupiah(nilai):
    tanda = "-" if nilai < 0 else ""
    return f"{tanda}Rp{abs(nilai):,}".replace(",", ".")


def validasi_tanggal(teks):
    """True jika tanggal valid dengan format YYYY-MM-DD."""
    try:
        datetime.strptime(teks, "%Y-%m-%d")
    except ValueError:
        return False
    return len(teks) == 10


def catat_transaksi():
    print("\n=== CATAT TRANSAKSI ===")
    tanggal = input("Tanggal (YYYY-MM-DD): ").strip()
    if not validasi_tanggal(tanggal):
        print("Gagal: tanggal tidak valid.")
        return
    keterangan = input("Keterangan: ").strip()
    if not keterangan:
        print("Gagal: keterangan tidak boleh kosong.")
        return
    debit = input("Kode akun debit: ").strip()
    kredit = input("Kode akun kredit: ").strip()
    if not akun_ada(debit) or not akun_ada(kredit):
        print("Gagal: kode akun tidak terdaftar.")
        return
    if debit == kredit:
        print("Gagal: akun debit dan kredit tidak boleh sama.")
        return
    nominal = input("Nominal (angka saja, tanpa titik): ").strip()
    if not nominal.isdecimal() or int(nominal) <= 0:
        print("Gagal: nominal harus bilangan bulat lebih dari 0.")
        return
    jurnal.append({"tanggal": tanggal, "keterangan": keterangan,
                   "debit": debit, "kredit": kredit, "nominal": int(nominal)})
    print("Transaksi berhasil dicatat.")


def tampilkan_jurnal():
    print("\n=== JURNAL UMUM ===")
    for t in sorted(jurnal, key=lambda item: item["tanggal"]):
        nominal = format_rupiah(t["nominal"])
        print(f"\n{t['tanggal']}  {t['keterangan']}")
        print(f"  (D) {daftar_akun[t['debit']]:<28}{nominal:>18}")
        print(f"      (K) {daftar_akun[t['kredit']]:<24}{nominal:>18}")


# ==================== MODUL BUKU BESAR ====================
def total_debit_akun(kode):
    return sum(t["nominal"] for t in jurnal if t["debit"] == kode)


def total_kredit_akun(kode):
    return sum(t["nominal"] for t in jurnal if t["kredit"] == kode)


def hitung_saldo(kode):
    """Saldo akun dihitung menurut saldo normalnya."""
    selisih = total_debit_akun(kode) - total_kredit_akun(kode)
    if saldo_normal(kode) == "debit":
        return selisih
    return -selisih


def tampilkan_buku_besar():
    print("\n=== BUKU BESAR ===")
    kode = input("Kode akun: ").strip()
    if not akun_ada(kode):
        print("Gagal: kode akun tidak terdaftar.")
        return
    print(f"\nAkun {kode} - {daftar_akun[kode]}")
    print(f"{'Tanggal':<12}{'Debit':>16}{'Kredit':>16}  Keterangan")
    for t in sorted(jurnal, key=lambda item: item["tanggal"]):
        if kode not in (t["debit"], t["kredit"]):
            continue
        debit = t["nominal"] if t["debit"] == kode else 0
        kredit = t["nominal"] if t["kredit"] == kode else 0
        print(f"{t['tanggal']:<12}{format_rupiah(debit):>16}"
              f"{format_rupiah(kredit):>16}  {t['keterangan']}")
    print(f"Saldo akhir: {format_rupiah(hitung_saldo(kode))}")


# ==================== MODUL NERACA SALDO ====================
def posisi_neraca(kode):
    """Kolom neraca saldo. Saldo negatif pindah ke kolom lawan."""
    posisi = saldo_normal(kode)
    if hitung_saldo(kode) < 0:
        return "kredit" if posisi == "debit" else "debit"
    return posisi


def total_debit_neraca():
    return sum(abs(hitung_saldo(k)) for k in daftar_akun
               if posisi_neraca(k) == "debit")


def total_kredit_neraca():
    return sum(abs(hitung_saldo(k)) for k in daftar_akun
               if posisi_neraca(k) == "kredit")


def is_seimbang():
    return total_debit_neraca() == total_kredit_neraca()


def tampilkan_neraca_saldo():
    print("\n=== NERACA SALDO ===")
    print(f"{'Kode':<6}{'Nama Akun':<25}{'Debit':>18}{'Kredit':>18}")
    for kode in sorted(daftar_akun):
        saldo = hitung_saldo(kode)
        if saldo == 0:
            continue
        nilai = format_rupiah(abs(saldo))
        debit = nilai if posisi_neraca(kode) == "debit" else ""
        kredit = nilai if posisi_neraca(kode) == "kredit" else ""
        print(f"{kode:<6}{daftar_akun[kode]:<25}{debit:>18}{kredit:>18}")
    print("-" * 67)
    print(f"{'TOTAL':<31}{format_rupiah(total_debit_neraca()):>18}"
          f"{format_rupiah(total_kredit_neraca()):>18}")
    print("Status:", "SEIMBANG" if is_seimbang() else "TIDAK SEIMBANG")


# ==================== MENU UTAMA ====================
def tampilkan_menu():
    print("\n===== SISTEM AKUNTANSI SEDERHANA =====")
    print("1. Daftar Akun")
    print("2. Tambah Akun")
    print("3. Catat Transaksi")
    print("4. Jurnal Umum")
    print("5. Buku Besar")
    print("6. Neraca Saldo")
    print("0. Keluar")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            tampilkan_daftar_akun()
        elif pilihan == "2":
            tambah_akun()
        elif pilihan == "3":
            catat_transakasi()
        elif pilihan == "4":
            tampilkan_jurnal()
        elif pilihan == "5":
            tampilkan_buku_besar()
        elif pilihan == "6":
            tampilkan_neraca_saldo()
        elif pilihan == "0":
            print("Terima kasih.")
            break
        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    main()
