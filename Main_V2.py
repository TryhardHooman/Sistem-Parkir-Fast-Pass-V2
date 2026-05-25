from FastPass_V2 import SistemParkir

def main():
    sistem = SistemParkir()

    while True:
        print("=== MENU SISTEM PARKIR ===")
        print("1. Kendaraan Masuk")
        print("2. Kendaraan Keluar")
        print("3. Lihat Kendaraan Parkir")
        print("4. Lihat Kapasitas")
        print("5. Keluar")

        pilihan = input("Pilih Menu: ")
        
        match pilihan:
            case "1":
                sistem.kendaraan_masuk()
            case "2":
                sistem.kendaraan_keluar()
            case "3":
                sistem.tampilkan_kendaraan()
            case "4":
                sistem.tampilkan_kapasitas()
            case "5":
                print("Terima Kasih!")
                break
            case _:
                print("Pilihan Tidak Valid!")

if __name__ == "__main__":
    main()