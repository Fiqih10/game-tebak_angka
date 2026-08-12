import random


def main():
    print("====================================")
    print("   Selamat Datang di Game Tebak Angka!   ")
    print("====================================")
    print("Saya telah memilih angka rahasia antara 1 sampai 100.")
    print("Bisakah kamu menebaknya?\n")

    # Komputer memilih angka acak antara 1 dan 100
    angka_rahasia = random.randint(1, 100)
    percobaan = 0

    while True:
        try:
            # Meminta input dari pemain
            tebakan = int(input("Masukkan tebakanmu (1-100): "))
            percobaan += 1

            # Validasi batasan angka
            if tebakan < 1 or tebakan > 100:
                print("⚠️ Angka harus di antara 1 dan 100!")
                continue

            # Mengecek tebakan
            if tebakan < angka_rahasia:
                print("❌ Terlalu rendah! Coba lagi  ya!!.\n")
            elif tebakan > angka_rahasia:
                print("❌ Terlalu tinggi! Coba lagi ya!!.\n")
            else:
                print(
                    f"\n🎉 Selamat! Tebakanmu benar: {angka_rahasia}"
                )
                print(
                    f"🏆 Kamu berhasil menebak dalam {percobaan} kali percobaan!"
                )
                break

        except ValueError:
            print("⚠️ Input tidak valid. Harap masukkan angka bulat!\n")


if __name__ == "__main__":
    main()