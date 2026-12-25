
from datetime import datetime


# ==================================================
#                 DATA PERUSAHAAN
# ==================================================

NAMA_USAHA = "LAUNDRY BERSIH"

# Daftar kode dan nama akun
daftar_akun = {
    "101": "Kas",
    "102": "Peralatan",
    "103": "Perlengkapan",
    "301": "Modal",
    "401": "Pendapatan Jasa",
    "501": "Beban Listrik"
}

jurnal = []  # Tempat menyimpan transaksi


# ==================================================
#                    FUNCTION
# ==================================================

def cari_nama_akun(kode):
    """Mencari nama akun berdasarkan kode akun."""
    return daftar_akun.get(kode)


def format_rupiah(nominal):
    """Mengubah angka menjadi format rupiah."""
    return "Rp " + format(nominal, ",").replace(",", ".")


def is_nominal_valid(nominal):
    """Memeriksa apakah nominal lebih besar dari 0."""
    return nominal > 0


def is_tanggal_valid(tanggal):
    """Memeriksa format dan kebenaran tanggal."""
    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
        return True

    except ValueError:
        return False


def validasi_transaksi(akun_d, akun_k, nominal):
    """Memeriksa kesalahan dalam transaksi."""

    # Memeriksa akun debit
    if cari_nama_akun(akun_d) is None:
        return f"Akun debit {akun_d} tidak terdaftar."

    # Memeriksa akun kredit
    if cari_nama_akun(akun_k) is None:
        return f"Akun kredit {akun_k} tidak terdaftar."

    # Memeriksa kesamaan akun
    if akun_d == akun_k:
        return "Akun debit dan kredit tidak boleh sama."

    # Memeriksa nominal
    if not is_nominal_valid(nominal):
        return "Nominal harus lebih besar dari 0."

    return ""


def total_jurnal():
    """Menghitung total seluruh nominal transaksi."""

    total = 0

    for t in jurnal:
        total += t["nominal"]

    return total


# ==================================================
#                   PROCEDURE
# ==================================================

def catat_jurnal(tanggal, ket, akun_d, akun_k, nominal):
    """Menambahkan transaksi ke dalam jurnal umum."""

    # Menyimpan data transaksi
    jurnal.append({
        "tanggal": tanggal,
        "keterangan": ket,
        "debit": akun_d,
        "kredit": akun_k,
        "nominal": nominal
    })

    print(f"\nTransaksi '{ket}' berhasil dicatat.")


def input_transaksi():
    """Meminta input transaksi dari pengguna."""

    print("\n========== INPUT TRANSAKSI ==========")

    # Memasukkan tanggal
    tanggal = input("Tanggal (YYYY-MM-DD): ").strip()

    if not is_tanggal_valid(tanggal):
        print("Format tanggal salah!")
        return

    # Memasukkan keterangan transaksi
    ket = input("Keterangan       : ").strip()

    # Memasukkan kode akun
    akun_d = input("Kode akun debit  : ").strip()
    akun_k = input("Kode akun kredit : ").strip()

    # Memasukkan nominal transaksi
    try:
        nominal = int(input("Nominal          : ").strip())

    except ValueError:
        print("Nominal harus berupa angka bulat.")
        return

    # Memeriksa validasi transaksi
    pesan = validasi_transaksi(akun_d, akun_k, nominal)

    if pesan != "":
        print("\nTransaksi gagal:", pesan)

    else:
        catat_jurnal(tanggal, ket, akun_d, akun_k, nominal)


def tampilkan_jurnal():
    """Menampilkan seluruh transaksi jurnal umum."""

    # Memeriksa apakah jurnal masih kosong
    if len(jurnal) == 0:
        print("\nJurnal masih kosong.")
        return

    # Menampilkan judul jurnal
    print("\n" + "=" * 85)
    print(f"{'JURNAL UMUM':^85}")
    print(f"{NAMA_USAHA:^85}")
    print("=" * 85)

    # Menampilkan kepala tabel
    print(
        f"{'Tanggal':<13}"
        f"{'Keterangan / Akun':<36}"
        f"{'Debit':>18}"
        f"{'Kredit':>18}"
    )

    print("-" * 85)

    # Menampilkan setiap transaksi
    for t in jurnal:

        nominal = format_rupiah(t["nominal"])

        # Menampilkan tanggal dan keterangan
        print(f"{t['tanggal']:<13}{t['keterangan']:<36}")

        # Menampilkan akun debit
        print(
            f"{'':<13}"
            f"{t['debit']} - {cari_nama_akun(t['debit']):<30}"
            f"{nominal:>18}"
        )

        # Menampilkan akun kredit
        print(
            f"{'':<13}"
            f"{t['kredit']} - {cari_nama_akun(t['kredit']):<30}"
            f"{'':>18}"
            f"{nominal:>18}"
        )

    # Menampilkan total jurnal
    print("-" * 85)

    total = format_rupiah(total_jurnal())

    print(f"{'TOTAL':<49}{total:>18}{total:>18}")
    print("=" * 85)


# ==================================================
#                  PROGRAM UTAMA
# ==================================================

while True:

    # Menampilkan menu utama
    print("\n========== MENU JURNAL UMUM ==========")
    print("1. Input Transaksi")
    print("2. Tampilkan Jurnal")
    print("3. Keluar")
    print("======================================")

    # Memilih menu
    pilihan = input("Pilih menu: ").strip()

    # Menjalankan menu sesuai pilihan
    if pilihan == "1":
        input_transaksi()

    elif pilihan == "2":
        tampilkan_jurnal()

    elif pilihan == "3":
        print("\nProgram selesai. Terima kasih!")
        break

    else:
        print("\nPilihan tidak tersedia. Silakan coba lagi.")
