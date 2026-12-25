"""Modul Jurnal Umum (Anggota 2)."""

from datetime import datetime

from akun import NAMA_USAHA, is_kode_valid, cari_nama_akun, format_rupiah

# Jurnal dimulai kosong; semua transaksi diinput oleh pengguna.
jurnal = []


def is_nominal_valid(nominal):
    """Mengembalikan True bila nominal lebih besar dari 0."""
    return nominal > 0


def ubah_tanggal(teks):
    """Mengembalikan tanggal berbentuk YYYY-MM-DD, atau kosong bila salah.

    Masukan boleh DD-MM-YYYY atau YYYY-MM-DD.
    """
    for pola in ("%d-%m-%Y", "%Y-%m-%d"):
        try:
            return datetime.strptime(teks, pola).strftime("%Y-%m-%d")
        except ValueError:
            pass
    return ""


def total_jurnal():
    """Mengembalikan total nominal seluruh transaksi."""
    total = 0
    for transaksi in jurnal:
        total += transaksi["nominal"]
    return total


def catat_jurnal(tanggal, ket, akun_d, akun_k, nominal):
    """Menambahkan satu transaksi ke jurnal umum."""
    jurnal.append({"tanggal": tanggal, "keterangan": ket,
                   "debit": akun_d, "kredit": akun_k,
                   "nominal": nominal})
    print("Transaksi berhasil dicatat.")


def input_transaksi():
    """Meminta data transaksi dari pengguna, memvalidasi, lalu mencatatnya."""
    print("\n=== INPUT TRANSAKSI ===")
    tanggal = ubah_tanggal(input("Tanggal (DD-MM-YYYY) : ").strip())
    if tanggal == "":
        print("Gagal: tanggal tidak valid.")
        return

    ket = input("Keterangan           : ").strip()
    if ket == "":
        print("Gagal: keterangan tidak boleh kosong.")
        return

    akun_d = input("Kode akun debit      : ").strip()
    if not is_kode_valid(akun_d):
        print("Gagal: kode akun debit tidak terdaftar.")
        return

    akun_k = input("Kode akun kredit     : ").strip()
    if not is_kode_valid(akun_k):
        print("Gagal: kode akun kredit tidak terdaftar.")
        return
    if akun_d == akun_k:
        print("Gagal: akun debit dan kredit tidak boleh sama.")
        return

    try:
        nominal = int(input("Nominal (tanpa titik): ").strip())
    except ValueError:
        print("Gagal: nominal harus berupa angka bulat.")
        return
    if not is_nominal_valid(nominal):
        print("Gagal: nominal harus lebih besar dari 0.")
        return

    catat_jurnal(tanggal, ket, akun_d, akun_k, nominal)


def tampilkan_jurnal():
    """Menampilkan seluruh transaksi urut tanggal."""
    if not jurnal:
        print("\nJurnal masih kosong.")
        return

    garis = "-" * 84
    print()
    print(NAMA_USAHA.center(84))
    print("JURNAL UMUM".center(84))
    print(garis)
    print(f"{'Tanggal':<12}{'Keterangan / Akun':<36}{'Debit':>18}{'Kredit':>18}")
    print(garis)
    for t in sorted(jurnal, key=lambda item: item["tanggal"]):
        nominal = format_rupiah(t["nominal"])
        debit = f"{t['debit']} {cari_nama_akun(t['debit'])}"
        kredit = f"    {t['kredit']} {cari_nama_akun(t['kredit'])}"
        print(f"{t['tanggal']:<12}{t['keterangan']}")
        print(f"{'':<12}{debit:<36}{nominal:>18}")
        print(f"{'':<12}{kredit:<36}{'':>18}{nominal:>18}")
    print(garis)
    total = format_rupiah(total_jurnal())
    print(f"{'TOTAL':<48}{total:>18}{total:>18}")
