"""Modul Neraca Saldo (Anggota 4)."""

from akun import cari_nama_akun, daftar_kode, format_rupiah, saldo_normal
from buku_besar import hitung_saldo


def nilai_debit(kode):
    """Mengembalikan saldo akun yang masuk kolom debit neraca saldo."""
    saldo = hitung_saldo(kode)
    if saldo_normal(kode) == "Kredit":
        saldo = -saldo
    return max(saldo, 0)


def nilai_kredit(kode):
    """Mengembalikan saldo akun yang masuk kolom kredit neraca saldo."""
    saldo = hitung_saldo(kode)
    if saldo_normal(kode) == "Debit":
        saldo = -saldo
    return max(saldo, 0)


def total_debit_neraca():
    """Mengembalikan total kolom debit neraca saldo."""
    return sum(nilai_debit(kode) for kode in daftar_kode())


def total_kredit_neraca():
    """Mengembalikan total kolom kredit neraca saldo."""
    return sum(nilai_kredit(kode) for kode in daftar_kode())


def is_seimbang():
    """Mengembalikan True bila total debit sama dengan total kredit."""
    return total_debit_neraca() == total_kredit_neraca()


def tampilkan_neraca_saldo():
    """Menampilkan neraca saldo beserta status keseimbangannya."""
    print("\nNERACA SALDO")
    print(f"{'Kode':<6}{'Nama Akun':<28}{'Debit':>16}{'Kredit':>16}")
    print("-" * 66)
    for kode in daftar_kode():
        debit = format_rupiah(nilai_debit(kode)) if nilai_debit(kode) else ""
        kredit = format_rupiah(nilai_kredit(kode)) if nilai_kredit(kode) else ""
        print(f"{kode:<6}{cari_nama_akun(kode):<28}{debit:>16}{kredit:>16}")
    print("-" * 66)
    print(f"{'':<6}{'TOTAL':<28}{format_rupiah(total_debit_neraca()):>16}"
          f"{format_rupiah(total_kredit_neraca()):>16}")
    print("Status:", "SEIMBANG" if is_seimbang() else "TIDAK SEIMBANG")
