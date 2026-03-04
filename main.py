from car import Car
from truck import Truck


def garis():
    print("=" * 55)


def main():
    print("\nSISTEM SIMULASI KENDARAAN - OOP & ERROR HANDLING")
    garis()

    try:
        mobil = Car("honda", "civic", 4)
        truk = Truck("isuzu", "elf", 1500)

        print("\n[SIMULASI MOBIL]")
        mobil.drive()
        mobil.honk()

        print("\n[SIMULASI TRUK]")
        truk.drive()
        truk.load(1000)
        truk.load(600)  # Ini akan menyebabkan OverflowError

    except Exception as error:
        print("\n[TERJADI ERROR]")
        print(f"Tipe Error : {type(error).__name__}")
        print(f"Pesan      : {error}")

    finally:
        garis()
        print("Program berakhir.\n")


if __name__ == "__main__":
    main()