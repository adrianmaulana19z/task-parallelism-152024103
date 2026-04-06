import threading
import time


# TASK PARALLELISM - NRP Ganjil (152024103)


def task_hitung_luas_lingkaran(radius):
    print(f"[Thread 1] Mulai menghitung luas lingkaran dengan radius={radius}")
    time.sleep(1)  # simulasi proses
    luas = 3.14159 * radius ** 2
    print(f"[Thread 1] Selesai → Luas Lingkaran = {luas:.2f}")

def task_hitung_faktorial(n):
    print(f"[Thread 2] Mulai menghitung faktorial dari {n}")
    time.sleep(1)  # simulasi proses
    hasil = 1
    for i in range(1, n + 1):
        hasil *= i
    print(f"[Thread 2] Selesai → Faktorial {n}! = {hasil}")

def task_cetak_bilangan_prima(limit):
    print(f"[Thread 3] Mulai mencari bilangan prima hingga {limit}")
    time.sleep(1)  # simulasi proses
    prima = []
    for num in range(2, limit + 1):
        is_prima = all(num % i != 0 for i in range(2, int(num**0.5) + 1))
        if is_prima:
            prima.append(num)
    print(f"[Thread 3] Selesai → Bilangan Prima: {prima}")


if __name__ == "__main__":
    print("=" * 55)
    print("  TASK PARALLELISM - NRP 152024103")
    print("  Setiap thread menjalankan TUGAS BERBEDA")
    print("=" * 55)

    # Buat 3 thread dengan tugas berbeda
    t1 = threading.Thread(target=task_hitung_luas_lingkaran, args=(7,))
    t2 = threading.Thread(target=task_hitung_faktorial, args=(8,))
    t3 = threading.Thread(target=task_cetak_bilangan_prima, args=(30,))

    start = time.time()

    # Jalankan semua thread bersamaan
    t1.start()
    t2.start()
    t3.start()

    # Tunggu semua selesai
    t1.join()
    t2.join()
    t3.join()

    end = time.time()

    print("=" * 55)
    print(f"  Semua tugas selesai dalam {end - start:.2f} detik")
    print("=" * 55)