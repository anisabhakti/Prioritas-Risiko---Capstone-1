#!/usr/bin/env python
# coding: utf-8

# In[1]:


# ==================================
# PROGRAM MANAJEMEN RISIKO (RPN)
# ==================================

risks = [{
        "kode": "PR001",
        "departemen": "Produksi",
        "nama": "Orange peel",
        "penyebab": "Viskositas terlalu tinggi",
        "prob": 6,
        "impact": 7,
        "detect": 5,
        "skor": 6 * 7 * 5
    },
    {
        "kode": "PR002",
        "departemen": "Produksi",
        "nama": "Salah pasang komponen",
        "penyebab": "Human error",
        "prob": 5,
        "impact": 8,
        "detect": 4,
        "skor": 5 * 8 * 4
    },
    {
        "kode": "KU001",
        "departemen": "Kualitas",
        "nama": "Material tidak sesuai",
        "penyebab": "Supplier issue",
        "prob": 4,
        "impact": 9,
        "detect": 5,
        "skor": 4 * 9 * 5
    },
    {
        "kode": "EI001",
        "departemen": "Ekspor-Impor",
        "nama": "Dokumen tidak lengkap",
        "penyebab": "Kurang checklist",
        "prob": 4,
        "impact": 8,
        "detect": 6,
        "skor": 4 * 8 * 6
    },
    {
        "kode": "HU001",
        "departemen": "Hukum",
        "nama": "Kontrak tidak lengkap",
        "penyebab": "Review kurang detail",
        "prob": 3,
        "impact": 9,
        "detect": 7,
        "skor": 3 * 9 * 7
    },
    {
        "kode": "FS001",
        "departemen": "Fasilitas",
        "nama": "Mesin breakdown",
        "penyebab": "Maintenance tidak rutin",
        "prob": 4,
        "impact": 10,
        "detect": 4,
        "skor": 4 * 10 * 4
    }
]
def tampilkan_tabel(data):
    print("\n=== DAFTAR RISIKO ===")
    print(f"{'No':<3} | {'Kode':<6} | {'Dept':<12} | {'Nama':<25} | {'Penyebab':<30} | {'P':<2} | {'I':<2} | {'D':<2} | {'Skor':<5}")
    print("-" * 100)

    for idx, r in enumerate(data):
        print(f"{idx+1:<3} | {r['kode']:<6} | {r['departemen']:<12} | {r['nama']:<25} | {r['penyebab']:<30} | {r['prob']:<2} | {r['impact']:<2} | {r['detect']:<2} | {r['skor']:<5}")

def tampilkan_risiko():
    if not risks:
        print("Belum ada risiko\n")
        return

    while True:
        print("\n=== MENU TAMPILKAN RISIKO ===")
        print("1. Tampilkan semua risiko")
        print("2. Filter berdasarkan departemen")
        print("3. Cancel")

        pilihan = input("Pilih menu (1/2/3): ")

        # VALIDASI INPUT
        if pilihan not in ["1", "2", "3"]:
            print("Input tidak valid!\n")
            continue  # ulangi menu ini lagi

        # CANCEL → balik ke menu utama
        if pilihan == "3":
            print("Kembali ke menu utama...\n")
            return

        # OPSI 1
        if pilihan == "1":
            data = risks

        # OPSI 2
        elif pilihan == "2":
            daftar_dept = sorted(set(r["departemen"] for r in risks))
            print("\nDaftar Departemen:")
            for d in daftar_dept:
                print("-", d)

            dept = input("\nMasukkan nama departemen: ")
            data = [r for r in risks if r["departemen"].lower() == dept.lower()]

            if not data:
                print("Tidak ada data pada departemen tersebut\n")
                continue

        # TAMPILKAN DATA
        tampilkan_tabel(data)

def tambah_risiko():
    while True:
        print("\n=== MENU TAMBAH RISIKO ===")
        print("1. Tambah Risiko")
        print("2. Cancel")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan not in ["1", "2"]:
            print("Input tidak valid!\n")
            continue

        # CANCEL
        if pilihan == "2":
            print("Kembali ke menu utama...\n")
            return

        # OPSI 1: Tambah Risiko
        if pilihan == "1":

            # VALIDASI KODE (TIDAK BOLEH SAMA)
            while True:
                kode = input("No. Kode : ")
                if any(r["kode"].lower() == kode.lower() for r in risks):
                    print("Kode sudah ada! Gunakan kode lain.\n")
                else:
                    break

            departemen = input("Nama Departemen : ")
            nama = input("Nama Risiko : ")
            penyebab = input("Nama Penyebab : ")

            # Function untuk validasi input angka 1-10
            def input_angka(pesan):
                while True:
                    try:
                        nilai = int(input(pesan))
                        if 1 <= nilai <= 10:
                            return nilai
                        else:
                            print("Input harus antara 1 sampai 10!")
                    except ValueError:
                        print("Input harus berupa angka!")

            p = input_angka("Probability (1-10) : ")
            i = input_angka("Impact (1-10)      : ")
            d = input_angka("Detection (1-10)   : ")

            skor = p * i * d

            # KONFIRMASI SEBELUM SAVE
            print("\n=== KONFIRMASI DATA ===")
            print(f"Kode       : {kode}")
            print(f"Departemen : {departemen}")
            print(f"Risiko     : {nama}")
            print(f"Penyebab   : {penyebab}")
            print(f"Skor       : {skor}")

            confirm = input("Simpan data? (y/n): ")

            if confirm.lower() == 'y':
                risks.append({
                    "kode": kode,
                    "departemen": departemen,
                    "nama": nama,
                    "penyebab": penyebab,
                    "prob": p,
                    "impact": i,
                    "detect": d,
                    "skor": skor
                })

                print("Risiko berhasil ditambahkan!\n")

                # tampilkan tabel setelah save
                tampilkan_tabel(risks)
                return
            else:
                print("Data tidak disimpan\n")
                return

def hapus_risiko():
    if not risks:
        print("Belum ada risiko\n")
        return

    while True:
        print("\n=== MENU HAPUS RISIKO ===")
        print("1. Hapus Data")
        print("2. Cancel")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan not in ["1", "2"]:
            print("Input tidak valid!\n")
            continue

        # CANCEL
        if pilihan == "2":
            print("Kembali ke menu utama...\n")
            return

        # OPSI 1: HAPUS DATA
        if pilihan == "1":
            tampilkan_tabel(risks)

            kode = input("\nMasukkan kode risiko yang ingin dihapus: ")

            # cari data berdasarkan kode
            data = next((r for r in risks if r["kode"].lower() == kode.lower()), None)

            if not data:
                print("Kode tidak ditemukan!\n")
                continue

            # konfirmasi
            konfirmasi = input(f"Yakin mau hapus '{data['nama']}'? (y/n): ")

            if konfirmasi.lower() == 'y':
                risks.remove(data)
                print(f"Risiko '{data['nama']}' berhasil dihapus!\n")

                # tampilkan tabel setelah hapus
                tampilkan_tabel(risks)
                return
            else:
                print("Penghapusan dibatalkan\n")
                return

def update_risiko():
    if not risks:
        print("Belum ada risiko\n")
        return

    while True:
        print("\n=== MENU UPDATE RISIKO ===")
        print("1. Update Data")
        print("2. Cancel")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan not in ["1", "2"]:
            print("Input tidak valid!\n")
            continue

        # CANCEL
        if pilihan == "2":
            print("Kembali ke menu utama...\n")
            return

        # OPSI 1: UPDATE DATA
        if pilihan == "1":
            tampilkan_tabel(risks)

            kode = input("\nMasukkan kode risiko yang ingin diupdate: ")

            # cari data berdasarkan kode
            r = next((x for x in risks if x["kode"].lower() == kode.lower()), None)

            if not r:
                print("Kode tidak ditemukan!\n")
                continue

            # tampilkan data terpilih
            print("\n=== DATA TERPILIH ===")
            print(f"Kode       : {r['kode']}")
            print(f"Departemen : {r['departemen']}")
            print(f"Nama       : {r['nama']}")
            print(f"Penyebab   : {r['penyebab']}")
            print(f"P/I/D      : {r['prob']} / {r['impact']} / {r['detect']}")
            print(f"Skor       : {r['skor']}")

            lanjut = input("\nLanjut update data? (y/n): ")
            if lanjut.lower() != 'y':
                print("Update dibatalkan\n")
                return

            print("\nTekan ENTER jika tidak ingin mengubah data")

            # update string
            kode_baru = input(f"Kode ({r['kode']}): ") or r['kode']
            departemen = input(f"Departemen ({r['departemen']}): ") or r['departemen']
            nama = input(f"Nama Risiko ({r['nama']}): ") or r['nama']
            penyebab = input(f"Penyebab ({r['penyebab']}): ") or r['penyebab']

            # validasi angka
            def input_update_angka(pesan, nilai_lama):
                while True:
                    try:
                        nilai = input(pesan)
                        if nilai == "":
                            return nilai_lama
                        nilai = int(nilai)
                        if 1 <= nilai <= 10:
                            return nilai
                        else:
                            print("Input harus antara 1 sampai 10!")
                    except ValueError:
                        print("Input harus angka!")

            p = input_update_angka(f"Probability ({r['prob']}): ", r['prob'])
            i = input_update_angka(f"Impact ({r['impact']}): ", r['impact'])
            d = input_update_angka(f"Detection ({r['detect']}): ", r['detect'])

            skor = p * i * d

            # KONFIRMASI FINAL
            print("\n=== KONFIRMASI UPDATE ===")
            print(f"Kode       : {kode_baru}")
            print(f"Departemen : {departemen}")
            print(f"Nama       : {nama}")
            print(f"Penyebab   : {penyebab}")
            print(f"Skor       : {skor}")

            confirm = input("Simpan perubahan? (y/n): ")

            if confirm.lower() == 'y':
                r.update({
                    "kode": kode_baru,
                    "departemen": departemen,
                    "nama": nama,
                    "penyebab": penyebab,
                    "prob": p,
                    "impact": i,
                    "detect": d,
                    "skor": skor
                })

                print("Risiko berhasil diupdate!\n")

                # tampilkan tabel setelah update
                tampilkan_tabel(risks)
                return
            else:
                print("Perubahan dibatalkan\n")
                return


def pilih_risiko_dan_action():
    if not risks:
        print("Belum ada risiko\n")
        return

    while True:
        print("\n=== MENU ACTION RISIKO ===")
        print("1. Pilih Risiko & Action")
        print("2. Cancel")

        pilihan = input("Pilih menu (1/2): ")

        if pilihan not in ["1", "2"]:
            print("Input tidak valid!\n")
            continue

        if pilihan == "2":
            print("Kembali ke menu utama...\n")
            return

        if pilihan == "1":
            urut = sorted(risks, key=lambda x: x["skor"], reverse=True)

            print("\n=== PRIORITAS RISIKO ===")
            print(f"{'No':<3} | {'Kode':<6} | {'Departemen':<15} | {'Nama':<25} | {'Penyebab':<30} | {'Skor':<5}")
            print("-" * 100)

            for i, r in enumerate(urut, 1):
                print(f"{i:<3} | {r['kode']:<6} | {r['departemen']:<15} | {r['nama']:<25} | {r['penyebab']:<30} | {r['skor']:<5}")

            hasil = []

            while True:
                kode = input("\nMasukkan kode risiko untuk diberi action: ")

                risiko = next((r for r in urut if r["kode"].lower() == kode.lower()), None)

                if not risiko:
                    print("Kode tidak ditemukan!\n")
                    continue

                # TAMPILKAN DATA TERPILIH
                print("\n=== DATA RISIKO TERPILIH ===")
                print(f"Kode       : {risiko['kode']}")
                print(f"Departemen : {risiko['departemen']}")
                print(f"Nama       : {risiko['nama']}")
                print(f"Penyebab   : {risiko['penyebab']}")
                print(f"Skor       : {risiko['skor']}")

                lanjut_action = input("\nLanjut isi action? (y/n): ")
                if lanjut_action.lower() != "y":
                    print("Input action dibatalkan\n")
                    continue

                action = input(f"Action recommendation untuk '{risiko['nama']}': ")

                hasil.append({
                    "kode": risiko["kode"],
                    "departemen": risiko["departemen"],
                    "nama": risiko["nama"],
                    "penyebab": risiko["penyebab"],
                    "skor": risiko["skor"],
                    "action": action
                })

                lanjut = input("Tambah action untuk risiko lain? (y/n): ")
                if lanjut.lower() != 'y':
                    break

            print("\n=== HASIL AKHIR ===")
            print(f"{'No':<3} | {'Kode':<6} | {'Departemen':<15} | {'Nama':<25} | {'Penyebab':<30} | {'Skor':<5} | {'Action Recommendation':<30}")
            print("-" * 120)

            for i, h in enumerate(hasil, 1):
                print(f"{i:<3} | {h['kode']:<6} | {h['departemen']:<15} | {h['nama']:<25} | {h['penyebab']:<30} | {h['skor']:<5} | {h['action']:<30}")

            return

# ==================================
# MENU UTAMA
# ==================================

def main():
    while True:
        print("\n=== MANAJEMEN RISIKO ===")
        print("1. Tampilkan Semua Risiko")
        print("2. Tambah Risiko")
        print("3. Hapus Risiko")
        print("4. Update Risiko")
        print("5. Pilih Prioritas Risiko & Action")
        print("6. Exit")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            tampilkan_risiko()
        elif pilih == "2":
            tambah_risiko()
        elif pilih == "3":
            hapus_risiko()
        elif pilih == "4":
            update_risiko()
        elif pilih == "5":
            pilih_risiko_dan_action()
        elif pilih == "6":
            print("Selesai")
            break
        else:
            print("Menu salah!")


main()


# In[ ]:




