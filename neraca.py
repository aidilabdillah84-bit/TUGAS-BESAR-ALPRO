"""Modul Neraca Saldo (Anggota 4)."""

from akun import daftar_akun, cari_nama_akun, saldo_normal, format_rupiah
from buku_besar import hitung_saldo


def posisi_saldo(kode):
    """Mengembalikan (debit, kredit) untuk saldo satu akun di neraca saldo."""
    saldo = hitung_saldo(kode)
    di_debit = saldo_normal(kode) == "D"
    if saldo < 0:  # saldo berlawanan dengan saldo normal, pindah sisi
        di_debit = not di_debit
        saldo = -saldo
    if di_debit:
        return saldo, 0
    return 0, saldo


def total_debit_neraca():
    """Mengembalikan total kolom debit neraca saldo."""
    total = 0
    for kode in daftar_akun:
        total += posisi_saldo(kode)[0]
    return total


def total_kredit_neraca():
    """Mengembalikan total kolom kredit neraca saldo."""
    total = 0
    for kode in daftar_akun:
        total += posisi_saldo(kode)[1]
    return total


def is_seimbang():
    """Mengembalikan True bila total debit sama dengan total kredit."""
    return total_debit_neraca() == total_kredit_neraca()


def tampilkan_neraca_saldo():
    """Menampilkan neraca saldo semua akun yang memiliki saldo."""
    garis = "-" * 68
    print("LAUNDRY BERSIH".center(68))
    print("NERACA SALDO".center(68))
    print(garis)
    print(f"{'Kode':<6}{'Nama Akun':<26}{'Debit':>18}{'Kredit':>18}")
    print(garis)
    for kode in sorted(daftar_akun):
        debit, kredit = posisi_saldo(kode)
        if debit == 0 and kredit == 0:
            continue
        teks_debit = format_rupiah(debit) if debit else ""
        teks_kredit = format_rupiah(kredit) if kredit else ""
        print(f"{kode:<6}{cari_nama_akun(kode):<26}{teks_debit:>18}{teks_kredit:>18}")
    print(garis)
    print(f"{'TOTAL':<32}{format_rupiah(total_debit_neraca()):>18}"
          f"{format_rupiah(total_kredit_neraca()):>18}")
    print("Status:", "SEIMBANG" if is_seimbang() else "TIDAK SEIMBANG")
