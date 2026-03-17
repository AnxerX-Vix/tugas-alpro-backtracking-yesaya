import time

# 1 = Jalan yang bisa dilewati
# 0 = Tembok
maze = [
    [1, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 0, 1, 0, 1, 0, 1],
    [1, 1, 0, 1, 1, 1, 0, 1],
    [0, 1, 0, 0, 0, 0, 0, 1],
    [0, 1, 1, 1, 1, 1, 0, 1],
    [0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 0, 1, 0, 1],
    [1, 0, 0, 1, 1, 1, 0, 1]
]

# Menghitung ukuran peta secara otomatis
N = len(maze)

# Matriks solusi untuk menyimpan jejak tikus
solution = [[0 for _ in range(N)] for _ in range(N)]

# Pintu keluar ditentukan di pojok kanan bawah
exit_x = N - 1
exit_y = N - 1

def print_initial_maze():
    """Menampilkan peta awal beserta nomor koordinat untuk memudahkan input"""
    print("\n--- PETA LABIRIN SAAT INI ---")
    
    # Membuat header nomor kolom agar pas dengan ukuran N
    col_header = "    " + "   ".join([str(i) for i in range(N)]) + "  (Kolom)"
    print(col_header)
    print("  " + "-" * (N * 4 + 1))
    
    for i in range(N):
        row_str = f"{i} | " # Menampilkan nomor baris di sebelah kiri
        for j in range(N):
            if i == exit_x and j == exit_y:
                row_str += " E  "  # E = Exit
            elif maze[i][j] == 0:
                row_str += " #  "  # # = Tembok
            else:
                row_str += " .  "  # . = Jalan kosong
        print(row_str)
    print("  " + "-" * (N * 4 + 1))
    print("(Baris)\n")

def print_maze(step_name):
    """Fungsi untuk menampilkan pergerakan di Terminal (CLI)"""
    print(f"\n--- {step_name} ---")
    for i in range(N):
        row_str = "    "
        for j in range(N):
            if solution[i][j] == 1:
                row_str += " R  "  # R = Rat (Tikus sedang berada di sini)
            elif solution[i][j] == 2:
                row_str += " x  "  # x = Mentok (jalan buntu)
            elif i == exit_x and j == exit_y:
                row_str += " E  "  # E = Exit
            elif maze[i][j] == 0:
                row_str += " #  "  # # = Tembok
            else:
                row_str += " .  "  # . = Jalan kosong
        print(row_str)
    
    # Jeda antar langkah
    time.sleep(0.5) 

def is_safe(x, y):
    """Mengecek apakah koordinat (x,y) aman untuk dilewati"""
    if x >= 0 and x < N and y >= 0 and y < N and maze[x][y] == 1 and solution[x][y] == 0:
        return True
    return False

def solve_maze(x, y):
    """Algoritma Utama: Backtracking"""
    # 1. Cek: Apakah sudah sampai di tujuan (Exit)?
    if x == exit_x and y == exit_y and maze[x][y] == 1:
        solution[x][y] = 1 
        print_maze("SAMPAI TUJUAN! (Solusi Ditemukan)")
        return True

    # 2. Cek apakah posisi saat ini aman untuk dilewati
    if is_safe(x, y):
        solution[x][y] = 1 
        print_maze(f"Tikus maju ke ({x}, {y})")

        # 3. Coba rute (Bawah, Kanan, Atas, Kiri)
        if solve_maze(x + 1, y): return True # Bawah
        if solve_maze(x, y + 1): return True # Kanan
        if solve_maze(x - 1, y): return True # Atas
        if solve_maze(x, y - 1): return True # Kiri

        # 4. Kalau semua mentok, BACKTRACK (jalan mundur)
        solution[x][y] = 2 
        print_maze(f"Mentok! Tikus MUNDUR dari ({x}, {y})")
        return False

    return False

if __name__ == "__main__":
    print("=== Simulasi Rat in a Maze (Backtracking) ===")
    print("Keterangan: R = Tikus | E = Exit | # = Tembok | . = Jalan | x = Buntu")
    
    print_initial_maze()
    
    print("Silakan lihat peta di atas. Pilih titik jalan (.) sebagai posisi awal tikus.")
    try:
        # Menyesuaikan instruksi input dengan ukuran peta (0 sampai N-1)
        start_x = int(input(f"Masukkan angka Baris awal tikus (0-{N-1}): "))
        start_y = int(input(f"Masukkan angka Kolom awal tikus (0-{N-1}): "))
        
        print("\nMemulai pencarian jalan...")
        
        if start_x == exit_x and start_y == exit_y:
            print("\nTikus sudah di pintu keluar!")
        elif is_safe(start_x, start_y):
            if solve_maze(start_x, start_y):
                print("\nTikus berhasil keluar!")
            else:
                print("\nTidak ada jalan keluar untuk tikus dari titik tersebut.")
        else:
            print("\nError: Posisi awal tidak valid! Kamu menaruh tikus di luar peta atau di tembok (#).")
            
    except ValueError:
        print("\nError: Harap masukkan angka yang valid!")