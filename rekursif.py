def faktorial(n, level=0):
    spasi = " " * level 
    
    if n < 0:
        raise ValueError("Input harus bilangan bulat non-negatif.")
    
    if n == 0 or n == 1:
        print(f"{spasi}[Base Case] faktorial({n}) = 1")
        return 1
    
    print(f"{spasi}[Turun] Menghitung {n} * faktorial({n-1})...")
    hasil_bawah = faktorial(n - 1, level + 1)
    
    hasil_total = n * hasil_bawah
    print(f"{spasi}[Naik] faktorial({n}) = {n} * {hasil_bawah} = {hasil_total}")
    return hasil_total

angka = 4
print(f"=== Pelacakan faktorial({angka}) ===")
jawaban = faktorial(angka)
print(f"hasil akhir : {jawaban}")

