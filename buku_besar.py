"""Modul Buku Besar (Anggota 3) - Sistem Akuntansi Laundry Bersih."""

from akun import (daftar_akun, is_kode_valid, cari_nama_akun, saldo_normal,
                  format_rupiah)
from jurnal import jurnal


def total_debit_akun(kode):
    """Mengembalikan total nominal akun pada sisi debit."""
    total = 0
    for transaksi in jurnal:
        if transaksi["debit"] == kode:
            total += transaksi["nominal"]
    return total


def total_kredit_akun(kode):
    """Mengembalikan total nominal akun pada sisi kredit."""
    total = 0
    for transaksi in jurnal:
        if transaksi["kredit"] == kode:
            total += transaksi["nominal"]
    return total


def hitung_saldo(kode):
    """Mengembalikan saldo akhir akun sesuai saldo normalnya."""
    if saldo_normal(kode) == "Debit":
        return total_debit_akun(kode) - total_kredit_akun(kode)
    return total_kredit_akun(kode) - total_debit_akun(kode)


def tampilkan_buku_besar(kode):
    """Menampilkan buku besar satu akun."""
    if not is_kode_valid(kode):
        print("Kode akun tidak terdaftar.")
    else:
        print("=" * 80)
        print(f"BUKU BESAR: {kode} - {cari_nama_akun(kode)}")
        print("=" * 80)
        print(f"{'Tanggal':<12}{'Keterangan':<36}{'Debit':>16}{'Kredit':>16}")
        print("-" * 80)
        for transaksi in sorted(jurnal, key=lambda item: item["tanggal"]):
            if kode in (transaksi["debit"], transaksi["kredit"]):
                debit = "-"
                kredit = "-"
                if transaksi["debit"] == kode:
                    debit = format_rupiah(transaksi["nominal"])
                else:
                    kredit = format_rupiah(transaksi["nominal"])
                print(f"{transaksi['tanggal']:<12}"
                      f"{transaksi['keterangan'][:35]:<36}"
                      f"{debit:>16}{kredit:>16}")
        print("-" * 80)
        print(f"{'TOTAL':<48}"
              f"{format_rupiah(total_debit_akun(kode)):>16}"
              f"{format_rupiah(total_kredit_akun(kode)):>16}")
        print(f"Saldo akhir: {format_rupiah(hitung_saldo(kode))}")
        print()


def tampilkan_semua_buku_besar():
    """Menampilkan buku besar semua akun, urut kode."""
    for kode in sorted(daftar_akun):
        tampilkan_buku_besar(kode)
