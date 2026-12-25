# ==========================================
# MODUL 5: LAPORAN KEUANGAN (ANGGOTA 5)
# ==========================================

def rupiah(angka):
    """Function bantu untuk memformat angka ke format Rupiah."""
    return "Rp" + f"{angka:,.0f}".replace(",", ".")

# --- KUMPULAN FUNCTION (MENGEMBALIKAN NILAI) ---

def hitung_total_pendapatan(daftar_akun, hitung_saldo):
    """Menghitung total seluruh akun pendapatan (kode awalan '4')."""
    total = 0
    for kode in daftar_akun:
        if kode.startswith("4"):
            total += hitung_saldo(kode)
    return total

def hitung_total_beban(daftar_akun, hitung_saldo):
    """Menghitung total seluruh akun beban (kode awalan '5')."""
    total = 0
    for kode in daftar_akun:
        if kode.startswith("5"):
            total += hitung_saldo(kode)
    return total

def hitung_laba_bersih(daftar_akun, hitung_saldo):
    """Menghitung laba bersih (Total Pendapatan - Total Beban)."""
    pendapatan = hitung_total_pendapatan(daftar_akun, hitung_saldo)
    beban = hitung_total_beban(daftar_akun, hitung_saldo)
    return pendapatan - beban

def hitung_modal_akhir(daftar_akun, hitung_saldo):
    """Menghitung modal akhir (Modal Awal + Laba Bersih - Prive)."""
    modal_awal = 0
    prive = 0
    for kode, nama in daftar_akun.items():
        if kode.startswith("3"):
            if "prive" in nama.lower():
                prive += hitung_saldo(kode)
            else:
                modal_awal += hitung_saldo(kode)
    laba_bersih = hitung_laba_bersih(daftar_akun, hitung_saldo)
    return modal_awal + laba_bersih - prive

# --- PROCEDURE UTAMA (MENAMPILKAN LAPORAN) ---

def tampilkan_laporan_keuangan(daftar_akun, hitung_saldo):
    """Procedure untuk mencetak Laporan Laba Rugi, Perubahan Modal, dan Neraca."""
    total_pendapatan = hitung_total_pendapatan(daftar_akun, hitung_saldo)
    total_beban = hitung_total_beban(daftar_akun, hitung_saldo)
    laba_bersih = hitung_laba_bersih(daftar_akun, hitung_saldo)
    modal_akhir = hitung_modal_akhir(daftar_akun, hitung_saldo)

    print("\n" + "=" * 46)
    print("       LAPORAN KEUANGAN LAUNDRY BERSIH       ")
    print("=" * 46)

    # 1. LAPORAN LABA RUGI
    print("\n--- 1. LAPORAN LABA RUGI ---")
    print("Pendapatan:")
    for kode, nama in daftar_akun.items():
        if kode.startswith("4"):
            print(f"  {kode} - {nama:<20} : {rupiah(hitung_saldo(kode))}")
    print(f"Total Pendapatan               : {rupiah(total_pendapatan)}")

    print("\nBeban Operasional:")
    for kode, nama in daftar_akun.items():
        if kode.startswith("5"):
            print(f"  {kode} - {nama:<20} : {rupiah(hitung_saldo(kode))}")
    print(f"Total Beban                    : {rupiah(total_beban)}")
    print("-" * 46)
    if laba_bersih >= 0:
        print(f"LABA BERSIH                    : {rupiah(laba_bersih)}")
    else:
        print(f"RUGI BERSIH                    : {rupiah(abs(laba_bersih))}")

    # 2. LAPORAN PERUBAHAN MODAL
    print("\n--- 2. LAPORAN PERUBAHAN MODAL ---")
    modal_awal = 0
    prive = 0
    for kode, nama in daftar_akun.items():
        if kode.startswith("3"):
            if "prive" in nama.lower():
                prive += hitung_saldo(kode)
            else:
                modal_awal += hitung_saldo(kode)

    print(f"Modal Awal                     : {rupiah(modal_awal)}")
    print(f"Laba Bersih                    : {rupiah(laba_bersih)}")
    if prive > 0:
        print(f"Prive                          : ({rupiah(prive)})")
    print("-" * 46)
    print(f"MODAL AKHIR                    : {rupiah(modal_akhir)}")

    # 3. NERACA (LAPORAN POSISI KEUANGAN)
    print("\n--- 3. NERACA (POSISI KEUANGAN) ---")
    print("AKTIVA (Harta):")
    total_aktiva = 0
    for kode, nama in daftar_akun.items():
        if kode.startswith("1"):
            saldo = hitung_saldo(kode)
            total_aktiva += saldo
            print(f"  {kode} - {nama:<20} : {rupiah(saldo)}")
    print(f"TOTAL AKTIVA                   : {rupiah(total_aktiva)}")

    print("\nPASIVA (Utang & Modal):")
    total_utang = 0
    for kode, nama in daftar_akun.items():
        if kode.startswith("2"):
            saldo = hitung_saldo(kode)
            total_utang += saldo
            print(f"  {kode} - {nama:<20} : {rupiah(saldo)}")
    print(f"  Modal Akhir                  : {rupiah(modal_akhir)}")
    total_pasiva = total_utang + modal_akhir
    print("-" * 46)
    print(f"TOTAL PASIVA                   : {rupiah(total_pasiva)}")
    print("=" * 46)
