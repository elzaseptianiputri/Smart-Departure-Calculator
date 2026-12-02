
print("===================================")
print("     SMART DEPARTURE CALCULATOR")
print("===================================")

# INPUT
jam_masuk = input("Masukkan jam masuk kerja (HH:MM): ")

try:
    durasi_perjalanan = int(input("Estimasi perjalanan (menit): "))
    waktu_antisipasi = int(input("Waktu antisipasi macet (menit): "))
    waktu_awal = int(input("Target tiba lebih awal (menit): "))

    # VALIDASI INPUT
    format_jam_valid = (
        len(jam_masuk) == 5
        and jam_masuk[2] == ":"
        and jam_masuk[:2].isdigit()
        and jam_masuk[3:].isdigit()
    )

    if not format_jam_valid:
        print("\nFormat jam tidak valid. Gunakan format HH:MM.")

    elif not (0 <= int(jam_masuk[:2]) < 24
              and 0 <= int(jam_masuk[3:]) < 60):
        print("\nJam tidak valid. Masukkan jam 00:00 sampai 23:59.")

    elif not (0 <= durasi_perjalanan <= 1440
              and 0 <= waktu_antisipasi <= 1440
              and 0 <= waktu_awal <= 1440):
        print("\nDurasi waktu harus berada di antara 0 dan 1440 menit.")

    else:
        # PROCESS
        jam = int(jam_masuk[:2])
        menit = int(jam_masuk[3:])

        total_menit = jam * 60 + menit

        # Total waktu perjalanan
        total_perjalanan = durasi_perjalanan + waktu_antisipasi

        # Menghitung target waktu sampai kantor
        waktu_sampai = total_menit - waktu_awal

        # Menghitung waktu keberangkatan
        waktu_berangkat = waktu_sampai - total_perjalanan

        # Menyesuaikan jika melewati tengah malam
        if waktu_berangkat < 0:
            waktu_berangkat += 1440
            hari = "Hari sebelumnya"
        else:
            hari = "Hari yang sama"

        if waktu_sampai < 0:
            waktu_sampai += 1440

        # Konversi waktu berangkat
        jam_berangkat = waktu_berangkat // 60
        menit_berangkat = waktu_berangkat % 60

        # Konversi waktu sampai
        jam_sampai = waktu_sampai // 60
        menit_sampai = waktu_sampai % 60

        # OUTPUT
        print("\n========== HASIL PERHITUNGAN ==========")
        print("Jam masuk kerja       :", jam_masuk)
        print("Durasi perjalanan     :", durasi_perjalanan, "menit")
        print("Waktu antisipasi      :", waktu_antisipasi, "menit")
        print("Total waktu perjalanan:", total_perjalanan, "menit")
        print("Target tiba lebih awal:", waktu_awal, "menit")

        print("---------------------------------------")
        print("Rekomendasi berangkat :",
              f"{jam_berangkat:02d}:{menit_berangkat:02d}")

        print("Perkiraan sampai      :",
              f"{jam_sampai:02d}:{menit_sampai:02d}")

        print("Jam masuk kantor      :", jam_masuk)
        print("Keterangan            :", hari)

except ValueError:
    print("\nInput durasi harus berupa angka bulat.")
