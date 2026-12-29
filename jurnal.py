"""Modul Jurnal Umum (Anggota 2): input dan tampil transaksi."""

import csv
import os
from datetime import datetime

from akun import (cari_nama_akun, daftar_akun, format_rupiah, is_kode_valid,
                  tambah_akun)

# jurnal umum: satu dictionary per transaksi, tanggal disimpan YYYY-MM-DD
jurnal = []

# lokasi file penyimpanan data (fitur bonus)
FOLDER = os.path.dirname(os.path.abspath(__file__))
FILE_AKUN = os.path.join(FOLDER, "akun.csv")
FILE_JURNAL = os.path.join(FOLDER, "jurnal.csv")
KOLOM = ["tanggal", "keterangan", "debit", "kredit", "nominal"]


def is_nominal_valid(nominal):
    """Mengembalikan True bila nominal lebih besar dari 0."""
    return nominal > 0


def baca_nominal(teks):
    """Mengubah teks (20000000 atau 20.000.000) menjadi angka, 0 bila salah."""
    bagian = teks.strip().split(".")
    if not all(b.isdecimal() for b in bagian):
        return 0
    if len(bagian) > 1:
        if len(bagian[0]) > 3 or any(len(b) != 3 for b in bagian[1:]):
            return 0
    return int("".join(bagian))


def ubah_ke_iso(teks):
    """Mengubah tanggal DD-MM-YYYY menjadi YYYY-MM-DD, teks kosong bila salah."""
    try:
        return datetime.strptime(teks.strip(), "%d-%m-%Y").strftime("%Y-%m-%d")
    except ValueError:
        return ""


def format_tanggal(iso):
    """Mengubah tanggal YYYY-MM-DD menjadi DD-MM-YYYY."""
    return datetime.strptime(iso, "%Y-%m-%d").strftime("%d-%m-%Y")


def total_jurnal():
    """Mengembalikan jumlah seluruh nominal di jurnal."""
    return sum(t["nominal"] for t in jurnal)


def catat_jurnal(tanggal, ket, akun_d, akun_k, nominal):
    """Menambahkan satu transaksi ke jurnal umum."""
    jurnal.append({"tanggal": tanggal, "keterangan": ket,
                   "debit": akun_d, "kredit": akun_k, "nominal": nominal})
    print("Transaksi berhasil dicatat.")


def isi_transaksi(data):
    """Meminta data transaksi dan mengisinya ke dictionary data."""
    tanggal = ubah_ke_iso(input("Tanggal (DD-MM-YYYY): "))
    while tanggal == "":
        print("Tanggal tidak valid. Contoh: 01-01-2026")
        tanggal = ubah_ke_iso(input("Tanggal (DD-MM-YYYY): "))

    keterangan = input("Keterangan: ").strip()
    while keterangan == "":
        print("Keterangan tidak boleh kosong.")
        keterangan = input("Keterangan: ").strip()

    debit = input("Kode akun debit: ").strip()
    while not is_kode_valid(debit):
        print("Kode akun tidak terdaftar.")
        debit = input("Kode akun debit: ").strip()

    kredit = input("Kode akun kredit: ").strip()
    while not is_kode_valid(kredit) or kredit == debit:
        print("Kode harus terdaftar dan tidak boleh sama dengan akun debit.")
        kredit = input("Kode akun kredit: ").strip()

    nominal = baca_nominal(input("Nominal (Rp): "))
    while not is_nominal_valid(nominal):
        print("Nominal harus angka bulat lebih besar dari 0.")
        nominal = baca_nominal(input("Nominal (Rp): "))

    data.update({"tanggal": tanggal, "keterangan": keterangan,
                 "debit": debit, "kredit": kredit, "nominal": nominal})


def input_transaksi():
    """Menerima satu transaksi dari pengguna lalu mencatatnya."""
    data = {}
    isi_transaksi(data)
    catat_jurnal(data["tanggal"], data["keterangan"], data["debit"],
                 data["kredit"], data["nominal"])


def tampilkan_jurnal():
    """Menampilkan jurnal umum."""
    print(f"\n{'No':<4}{'Tanggal':<12}{'Keterangan / Akun':<40}"
          f"{'Debit':>15}{'Kredit':>15}")
    print("-" * 86)
    for nomor, t in enumerate(jurnal, start=1):
        nilai = format_rupiah(t["nominal"])
        print(f"{nomor:<4}{format_tanggal(t['tanggal']):<12}"
              f"{t['keterangan']}")
        print(f"{'':<16}{cari_nama_akun(t['debit']):<36}{nilai:>15}")
        print(f"{'':<20}{cari_nama_akun(t['kredit']):<32}{'':>15}{nilai:>15}")
    print("-" * 86)
    print(f"{'TOTAL':<56}{format_rupiah(total_jurnal()):>15}"
          f"{format_rupiah(total_jurnal()):>15}")


def simpan_data():
    """Menyimpan bagan akun dan jurnal ke file CSV."""
    with open(FILE_AKUN, "w", newline="", encoding="utf-8") as berkas:
        csv.writer(berkas).writerows(daftar_akun.items())
    with open(FILE_JURNAL, "w", newline="", encoding="utf-8") as berkas:
        penulis = csv.DictWriter(berkas, fieldnames=KOLOM)
        penulis.writeheader()
        for t in jurnal:
            penulis.writerow({**t, "tanggal": format_tanggal(t["tanggal"])})


def is_baris_valid(baris):
    """Mengembalikan True bila satu baris jurnal dari file memenuhi aturan."""
    return (ubah_ke_iso(baris.get("tanggal") or "") != ""
            and is_kode_valid(baris.get("debit"))
            and is_kode_valid(baris.get("kredit"))
            and baris["debit"] != baris["kredit"]
            and is_nominal_valid(baca_nominal(baris.get("nominal") or "")))


def muat_data():
    """Memuat bagan akun dan jurnal dari file CSV bila ada."""
    if os.path.exists(FILE_AKUN):
        with open(FILE_AKUN, newline="", encoding="utf-8") as berkas:
            for baris in csv.reader(berkas):
                if len(baris) == 2 and not is_kode_valid(baris[0]):
                    tambah_akun(baris[0], baris[1])
    if os.path.exists(FILE_JURNAL):
        with open(FILE_JURNAL, newline="", encoding="utf-8") as berkas:
            for baris in csv.DictReader(berkas):
                if is_baris_valid(baris):
                    jurnal.append({
                        "tanggal": ubah_ke_iso(baris["tanggal"]),
                        "keterangan": baris.get("keterangan") or "",
                        "debit": baris["debit"],
                        "kredit": baris["kredit"],
                        "nominal": baca_nominal(baris["nominal"]),
                    })
                else:
                    print("Baris tidak valid dilewati:", baris)
