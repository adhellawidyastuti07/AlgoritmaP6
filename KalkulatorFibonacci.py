def fibonacci(n):
    a, b = 1, 1
    print("Barisan Fibonacci sebanyak", n, "suku:")
    
    for i in range(n):
        print(a, end=", " if i < n-1 else "\n")
        a, b = b, a + b


def perkalian():
    bil1 = int(input("Masukkan Suatu Bilangan Bulat : "))
    bil2 = int(input("Masukkan Suatu Bilangan Pengali : "))
    hasil = bil1 * bil2
    print(f"\n{bil1} x {bil2} = {hasil}")


while True:
    print("\n=== Menu Pilihan ===")
    print("1. Barisan Fibonacci")
    print("2. M Kali N")
    print("0. Keluar")

    pilih = input("Pilih Menu : ")

    if pilih == "1":
        jumlah = int(input("\nMasukkan Jumlah Suku : "))
        fibonacci(jumlah)

    elif pilih == "2":
        perkalian()

    elif pilih == "0":
        print("Program selesai.")
        break

    else:
        print("Pilihan tidak valid!")