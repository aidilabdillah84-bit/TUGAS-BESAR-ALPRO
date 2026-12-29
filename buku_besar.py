"""Modul Buku Besar (Anggota 3): mutasi dan saldo per akun."""

from akun import (cari_nama_akun, daftar_kode, format_rupiah, is_kode_valid,
                  saldo_normal)
from jurnal import format_tanggal, jurnal


def total_debit_akun(kode):
    """Mengembalikan total nominal pada sisi debit sebuah akun."""
    return sum(t["nominal"] for t in jurnal if t["debit"] == kode)


def total_kredit_akun(kode):
    """Mengembalikan total nominal pada sisi kredit sebuah akun."""
    return sum(t["nominal"] for t in jurnal if t["kredit"] == kode)


def hitung_saldo(kode):
    """Mengembalikan saldo akhir akun sesuai saldo normalnya."""
    selisih = total_debit_akun(kode) - total_kredit_akun(kode)
    if saldo_normal(kode) == "Debit":
        return selisih
    return -selisih


def tampilkan_buku_besar(kode):
    """Menampilkan buku besar satu akun."""
    if not is_kode_valid(kode):
        print("Kode akun tidak terdaftar.")
        return

    print(f"\nBUKU BESAR {kode} - {cari_nama_akun(kode)}"
          f" (saldo normal {saldo_normal(kode)})")
    print(f"{'Tanggal':<12}{'Keterangan':<36}{'Debit':>15}{'Kredit':>15}")
    print("-" * 78)
    for t in sorted(jurnal, key=lambda x: x["tanggal"]):
        if kode in (t["debit"], t["kredit"]):
            nilai = format_rupiah(t["nominal"])
            debit = nilai if t["debit"] == kode else ""
            kredit = nilai if t["kredit"] == kode else ""
            print(f"{format_tanggal(t['tanggal']):<12}"
                  f"{t['keterangan'][:34]:<36}{debit:>15}{kredit:>15}")
    print("-" * 78)
    print(f"{'Total':<48}{format_rupiah(total_debit_akun(kode)):>15}"
          f"{format_rupiah(total_kredit_akun(kode)):>15}")
    print(f"Saldo akhir: {format_rupiah(hitung_saldo(kode))}")


def tampilkan_semua_buku_besar():
    """Menampilkan buku besar seluruh akun."""
    for kode in daftar_kode():
        tampilkan_buku_besar(kode)


def menu_buku_besar():
    """Menanyakan akun yang buku besarnya ingin dilihat."""
    kode = input("Kode akun (kosongkan untuk semua akun): ").strip()
    if kode == "":
        tampilkan_semua_buku_besar()
    else:
        tampilkan_buku_besar(kode)
