"""Modul Laporan Keuangan (Anggota 5)."""

from akun import cari_nama_akun, daftar_kode, format_rupiah
from buku_besar import hitung_saldo
from jurnal import jurnal

NAMA_USAHA = "LAUNDRY BERSIH"
NAMA_BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli",
              "Agustus", "September", "Oktober", "November", "Desember"]


def total_kelompok(kelompok):
    """Mengembalikan total saldo semua akun dalam satu kelompok."""
    return sum(hitung_saldo(kode) for kode in daftar_kode(kelompok))


def total_pendapatan():
    """Mengembalikan total pendapatan."""
    return total_kelompok("4")


def total_beban():
    """Mengembalikan total beban."""
    return total_kelompok("5")


def hitung_laba_bersih():
    """Mengembalikan laba bersih (negatif berarti rugi)."""
    return total_pendapatan() - total_beban()


def hitung_modal_akhir():
    """Mengembalikan modal awal ditambah laba atau dikurangi rugi."""
    return total_kelompok("3") + hitung_laba_bersih()


def teks_periode():
    """Mengembalikan keterangan periode dari tanggal transaksi terakhir."""
    if not jurnal:
        return "Belum ada transaksi"
    tahun, bulan, hari = max(t["tanggal"] for t in jurnal).split("-")
    return (f"Periode yang berakhir {int(hari)} "
            f"{NAMA_BULAN[int(bulan) - 1]} {tahun}")


def tampilkan_judul(judul):
    """Menampilkan kepala laporan."""
    print("\n" + "=" * 46)
    print(NAMA_USAHA.center(46))
    print(judul.center(46))
    print(teks_periode().center(46))
    print("=" * 46)


def tampilkan_baris(label, nilai):
    """Menampilkan satu baris laporan berisi label dan nominal."""
    print(f"{label:<28}{format_rupiah(nilai):>18}")


def tampilkan_rincian(kelompok):
    """Menampilkan setiap akun dalam satu kelompok beserta saldonya."""
    for kode in daftar_kode(kelompok):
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
    tampilkan_baris("LABA BERSIH" if laba >= 0 else "RUGI BERSIH", abs(laba))


def tampilkan_perubahan_modal():
    """Menampilkan laporan perubahan modal."""
    tampilkan_judul("LAPORAN PERUBAHAN MODAL")
    laba = hitung_laba_bersih()
    tampilkan_baris("Modal Awal", total_kelompok("3"))
    tampilkan_baris("Laba Bersih" if laba >= 0 else "Rugi Bersih", abs(laba))
    print("-" * 46)
    tampilkan_baris("MODAL AKHIR", hitung_modal_akhir())


def tampilkan_posisi_keuangan():
    """Menampilkan laporan posisi keuangan (neraca)."""
    tampilkan_judul("LAPORAN POSISI KEUANGAN")
    print("Aset:")
    tampilkan_rincian("1")
    tampilkan_baris("TOTAL ASET", total_kelompok("1"))
    print("Kewajiban:")
    tampilkan_rincian("2")
    tampilkan_baris("Total Kewajiban", total_kelompok("2"))
    tampilkan_baris("Modal Akhir", hitung_modal_akhir())
    print("-" * 46)
    tampilkan_baris("TOTAL KEWAJIBAN + MODAL",
                    total_kelompok("2") + hitung_modal_akhir())
