"""Modul Akun (Anggota 1)."""

NAMA_USAHA = "LAUNDRY BERSIH"

# Bagan akun awal sesuai Tabel 1: kode -> nama akun
daftar_akun = {
    "101": "Kas",
    "102": "Piutang Usaha",
    "103": "Perlengkapan",
    "201": "Utang Usaha",
    "301": "Modal Ibu Rina",
    "401": "Pendapatan Jasa",
    "501": "Beban Gaji",
    "502": "Beban Sewa",
    "503": "Beban Listrik",
}


def is_kode_valid(kode):
    """Mengembalikan True bila kode akun sudah terdaftar."""
    return kode in daftar_akun


def is_format_kode_benar(kode):
    """Mengembalikan True bila kode terdiri dari 3 angka berawalan 1-5."""
    return len(kode) == 3 and kode.isdecimal() and kode[0] in "12345"


def cari_nama_akun(kode):
    """Mengembalikan nama akun, atau teks kosong bila tidak terdaftar."""
    return daftar_akun.get(kode, "")


def saldo_normal(kode):
    """Mengembalikan saldo normal akun: Aset dan Beban Debit, lainnya Kredit."""
    if kode[0] in "15":
        return "Debit"
    return "Kredit"


def format_rupiah(angka):
    """Mengembalikan angka dalam format rupiah, misalnya Rp18.000.000."""
    tanda = "-" if angka < 0 else ""
    return tanda + "Rp" + f"{abs(angka):,}".replace(",", ".")


def tampilkan_daftar_akun():
    """Menampilkan bagan akun urut kode."""
    print("\n=== BAGAN AKUN ===")
    print(f"{'Kode':<6}{'Nama Akun':<26}Saldo Normal")
    for kode in sorted(daftar_akun):
        print(f"{kode:<6}{cari_nama_akun(kode):<26}{saldo_normal(kode)}")


def tambah_akun(kode, nama):
    """Menambahkan akun baru bila kode dan nama memenuhi syarat."""
    if not is_format_kode_benar(kode):
        print("Gagal: kode harus 3 angka dan diawali 1-5.")
    elif is_kode_valid(kode):
        print(f"Gagal: kode {kode} sudah dipakai ({cari_nama_akun(kode)}).")
    elif nama == "":
        print("Gagal: nama akun tidak boleh kosong.")
    else:
        daftar_akun[kode] = nama
        print(f"Akun {kode} - {nama} berhasil ditambahkan.")
