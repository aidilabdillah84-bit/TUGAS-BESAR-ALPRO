"""Sistem Akuntansi Sederhana: menu utama (Anggota 1)."""

from akun import tampilkan_daftar_akun, tambah_akun
from jurnal import input_transaksi, tampilkan_jurnal
from buku_besar import tampilkan_buku_besar, tampilkan_semua_buku_besar
from neraca import tampilkan_neraca_saldo
from laporan import (tampilkan_laba_rugi, tampilkan_perubahan_modal,
                     tampilkan_posisi_keuangan)


def tampilkan_menu():
    """Menampilkan pilihan menu."""
    print("\n===== SISTEM AKUNTANSI SEDERHANA =====")
    print("1. Lihat bagan akun")
    print("2. Tambah akun baru")
    print("3. Input transaksi")
    print("4. Lihat jurnal umum")
    print("5. Lihat buku besar")
    print("6. Lihat neraca saldo")
    print("7. Laporan laba rugi")
    print("8. Laporan perubahan modal")
    print("9. Laporan posisi keuangan")
    print("0. Keluar")


def main():
    """Menjalankan menu sampai pengguna memilih keluar."""
    pilihan = ""
    while pilihan != "0":
        tampilkan_menu()
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "1":
            tampilkan_daftar_akun()
        elif pilihan == "2":
            kode = input("Kode akun (3 angka): ").strip()
            nama = input("Nama akun          : ").strip()
            tambah_akun(kode, nama)
        elif pilihan == "3":
            input_transaksi()
        elif pilihan == "4":
            tampilkan_jurnal()
        elif pilihan == "5":
            kode = input("Kode akun (kosongkan untuk semua): ").strip()
            if kode == "":
                tampilkan_semua_buku_besar()
            else:
                tampilkan_buku_besar(kode)
        elif pilihan == "6":
            tampilkan_neraca_saldo()
        elif pilihan == "7":
            tampilkan_laba_rugi()
        elif pilihan == "8":
            tampilkan_perubahan_modal()
        elif pilihan == "9":
            tampilkan_posisi_keuangan()
        elif pilihan == "0":
            print("Terima kasih.")
        else:
            print("Pilihan tidak tersedia.")


main()
