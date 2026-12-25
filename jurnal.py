"""Modul Jurnal Umum (Anggota 2)."""
from datetime import datetime


# ==================================================
#                  DATA JURNAL
# ==================================================

# Bagan akun sesuai deskripsi tugas besar
daftar_akun = {
    "101": "Kas",
    "102": "Piutang Usaha",
    "103": "Perlengkapan",
    "201": "Utang Usaha",
    "301": "Modal Ibu Rina",
    "401": "Pendapatan Jasa",
    "501": "Beban Gaji",
    "502": "Beban Sewa",
    "503": "Beban Listrik"
}

NAMA_USAHA = "LAUNDRY BERSIH"

# Menyimpan seluruh transaksi jurnal
jurnal = []


# ==================================================
#                    FUNCTION
# ==================================================

def cari_nama_akun(kode):
    """Mengembalikan nama akun berdasarkan kode."""
    return daftar_akun.get(kode)


def format_rupiah(angka):
    """Mengubah angka menjadi format rupiah."""
    return "Rp" + format(angka, ",").replace(",", ".")


def is_nominal_valid(nominal):
    """Mengembalikan True bila nominal lebih besar dari 0."""
    return nominal > 0


def is_tanggal_valid(tanggal):
    """Memeriksa format tanggal YYYY-MM-DD dan kebenarannya."""
    try:
        datetime.strptime(tanggal, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validasi_transaksi(akun_d, akun_k, nominal):
    """Mengembalikan pesan kesalahan bila transaksi tidak valid."""

    if cari_nama_akun(akun_d) is None:
        return f"Akun debit {akun_d} tidak terdaftar."

    if cari_nama_akun(akun_k) is None:
        return f"Akun kredit {akun_k} tidak terdaftar."

    if akun_d == akun_k:
        return "Akun debit dan kredit tidak boleh sama."

    if not is_nominal_valid(nominal):
        return "Nominal harus lebih besar dari 0."

    return ""


def total_jurnal():
    """Mengembalikan jumlah nominal seluruh transaksi."""
    total = 0

    for t in jurnal:
        total += t["nominal"]

    return total


# ==================================================
#                   PROCEDURE
# ==================================================

def catat_jurnal(tanggal, ket, akun_d, akun_k, nominal):
    """Menambahkan satu transaksi ke jurnal umum."""

    jurnal.append({
        "tanggal": tanggal,
        "keterangan": ket,
        "debit": akun_d,
        "kredit": akun_k,
        "nominal": nominal
    })

    print("Transaksi berhasil dicatat.")


def input_transaksi():
    """Meminta data transaksi, memvalidasi, lalu mencatatnya."""

    print("\n========== INPUT TRANSAKSI ==========")

    tanggal = input("Tanggal (YYYY-MM-DD): ").strip()

    if not is_tanggal_valid(tanggal):
        print("Format tanggal salah.")
        return

    ket = input("Keterangan       : ").strip()
    akun_d = input("Kode akun debit  : ").strip()
    akun_k = input("Kode akun kredit : ").strip()

    try:
        nominal = int(input("Nominal          : ").strip())
    except ValueError:
        print("Nominal harus berupa angka.")
        return

    pesan = validasi_transaksi(akun_d, akun_k, nominal)

    if pesan != "":
        print("Transaksi gagal:", pesan)
    else:
        catat_jurnal(tanggal, ket, akun_d, akun_k, nominal)


def tampilkan_jurnal():
    """Menampilkan seluruh transaksi jurnal umum."""

    if len(jurnal) == 0:
        print("Jurnal masih kosong.")
        return

    print("\n" + "=" * 100)
    print(f"{NAMA_USAHA:^100}")
    print(f"{'JURNAL UMUM':^100}")
    print(f"{'Periode Januari 2026':^100}")
    print("=" * 100)

    print(
        f"{'Tanggal':<13}"
        f"{'Keterangan / Akun':<40}"
        f"{'Debit':>23}"
        f"{'Kredit':>24}"
    )

    print("-" * 100)

    total_debit = 0
    total_kredit = 0

    for t in jurnal:

        nominal = format_rupiah(t["nominal"])

        # Menampilkan tanggal dan keterangan
        tanggal = datetime.strptime(
            t["tanggal"], "%Y-%m-%d"
        ).strftime("%d-%m-%Y")

        print(f"{tanggal:<13}{t['keterangan']:<40}")

        # Menampilkan akun debit
        print(
            f"{'':<13}"
            f"{t['debit']} - {cari_nama_akun(t['debit']):<32}"
            f"{nominal:>23}"
        )

        # Menampilkan akun kredit
        print(
            f"{'':<13}"
            f"{t['kredit']} - {cari_nama_akun(t['kredit']):<32}"
            f"{'':>23}"
            f"{nominal:>24}"
        )

        total_debit += t["nominal"]
        total_kredit += t["nominal"]

    print("-" * 100)

    # Menampilkan jumlah debit dan kredit
    print(
        f"{'TOTAL':<53}"
        f"{format_rupiah(total_debit):>23}"
        f"{format_rupiah(total_kredit):>24}"
    )

    print("=" * 100)


# ==================================================
#              CONTOH DATA PENGUJIAN
# ==================================================

# Memasukkan 10 transaksi sesuai Tabel 3
data_uji = [
    ("2026-01-01", "Setoran modal awal Ibu Rina",
     "101", "301", 20000000),

    ("2026-01-03", "Beli perlengkapan secara tunai",
     "103", "101", 3000000),

    ("2026-01-05", "Beli perlengkapan secara kredit",
     "103", "201", 2000000),

    ("2026-01-10", "Pendapatan jasa diterima tunai",
     "101", "401", 5000000),

    ("2026-01-15", "Pendapatan jasa secara kredit",
     "102", "401", 2500000),

    ("2026-01-20", "Bayar sewa tempat",
     "502", "101", 1500000),

    ("2026-01-25", "Bayar gaji karyawan",
     "501", "101", 2000000),

    ("2026-01-28", "Bayar tagihan listrik",
     "503", "101", 500000),

    ("2026-01-30", "Terima pelunasan sebagian piutang",
     "101", "102", 1000000),

    ("2026-01-31", "Bayar sebagian utang usaha",
     "201", "101", 1000000)
]

# Memasukkan data pengujian ke jurnal
for data in data_uji:
    pesan = validasi_transaksi(data[2], data[3], data[4])

    if pesan == "":
        catat_jurnal(*data)
    else:
        print("Transaksi gagal:", pesan)

# Menampilkan hasil jurnal umum
tampilkan_jurnal()
