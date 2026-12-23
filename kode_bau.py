"""Modul contoh untuk latihan memperbaiki kualitas kode."""

import math

NILAI_AWAL = 10


def hitung_nilai(nilai_a, nilai_b):
    """Menjumlahkan dua nilai lalu mengalikan hasilnya dengan NILAI_AWAL.

    Args:
        nilai_a: Nilai pertama yang akan dijumlahkan.
        nilai_b: Nilai kedua yang akan dijumlahkan.

    Returns:
        Hasil operasi hitung dalam bentuk bilangan bulat.
    """
    jumlah = nilai_a + nilai_b
    return int(jumlah * NILAI_AWAL)


def main():
    """Menjalankan contoh perhitungan sederhana."""
    hasil = hitung_nilai(2, 3)
    akar = math.sqrt(hasil)
    print(f"Hasil: {hasil}, akar kuadrat: {akar:.2f}, kuadrat: {akar ** 2:.2f}")


if __name__ == "__main__":
    main()
