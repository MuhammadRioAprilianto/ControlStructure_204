n = int(input("Masukkan nilai n intuk mencetak bilangan ganjil: "))

print("Bilangan ganjil hingga", n, ":")
for i in range(1, n + 1, 2):
    print(i, end=" ")