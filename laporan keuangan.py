"""Modul Laporan Keuangan (Anggota 5)."""

from akun import NAMA_USAHA, daftar_akun, cari_nama_akun, format_rupiah
from buku_besar import hitung_saldo


def total_kelompok(digit):
    """Mengembalikan total saldo akun yang kodenya berawalan digit tertentu."""
    total = 0
    for kode in daftar_akun:
        if kode.startswith(digit):
            total += hitung_saldo(kode)
    return total


def total_pendapatan():
    """Mengembalikan total pendapatan."""
    return total_kelompok("4")


def total_beban():
    """Mengembalikan total beban."""
    return total_kelompok("5")


def hitung_laba_bersih():
    """Mengembalikan pendapatan dikurangi beban (negatif berarti rugi)."""
    return total_pendapatan() - total_beban()


def hitung_modal_akhir():
    """Mengembalikan modal ditambah laba bersih."""
    return total_kelompok("3") + hitung_laba_bersih()


def tampilkan_judul(judul):
    """Menampilkan kepala laporan."""
    print("\n" + "=" * 46)
    print(NAMA_USAHA.center(46))
    print(judul.center(46))
    print("=" * 46)


def tampilkan_baris(label, nilai):
    """Menampilkan satu baris berisi label dan nominal rupiah."""
    print(f"{label:<28}{format_rupiah(nilai):>18}")


def tampilkan_rincian(digit):
    """Menampilkan saldo setiap akun dalam satu kelompok."""
    for kode in sorted(daftar_akun):
        if kode.startswith(digit):
            tampilkan_baris("  " + cari_nama_akun(kode), hitung_saldo(kode))


def tampilkan_laba_rugi():
    """Menampilkan laporan laba rugi."""
    tampilkan_judul("LAPORAN LABA RUGI")
    print("Pendapatan:")
    tampilkan_rincian("4")
    tampilkan_baris("Total Pendapatan", total_pendapatan())
    print("Beban:")
    tampilkan_rincian("5")
    tampilkan_baris("Total Beban", total_beban())
    print("-" * 46)
    laba = hitung_laba_bersih()
    if laba >= 0:
        tampilkan_baris("LABA BERSIH", laba)
    else:
        tampilkan_baris("RUGI BERSIH", -laba)


def tampilkan_perubahan_modal():
    """Menampilkan laporan perubahan modal."""
    tampilkan_judul("LAPORAN PERUBAHAN MODAL")
    tampilkan_baris("Modal Awal", total_kelompok("3"))
    laba = hitung_laba_bersih()
    if laba >= 0:
        tampilkan_baris("Laba Bersih", laba)
    else:
        tampilkan_baris("Rugi Bersih", -laba)
    print("-" * 46)
    tampilkan_baris("MODAL AKHIR", hitung_modal_akhir())


def tampilkan_posisi_keuangan():
    """Menampilkan laporan posisi keuangan (fitur bonus)."""
    tampilkan_judul("LAPORAN POSISI KEUANGAN")
    print("Aset:")
    tampilkan_rincian("1")
    tampilkan_baris("TOTAL ASET", total_kelompok("1"))
    print("Utang dan Modal:")
    tampilkan_rincian("2")
    tampilkan_baris("  Modal Akhir", hitung_modal_akhir())
    tampilkan_baris("TOTAL UTANG DAN MODAL",
                    total_kelompok("2") + hitung_modal_akhir())
