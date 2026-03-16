"""
Laporan Implementasi Visualisasi Algoritma Backtracking - N-Queens Problem
Arsitektur O(1) Constraint Validation berbasis struktur Hashing Set
Dirancang untuk integrasi simulasi sinkron menggunakan Python Tkinter
"""

import tkinter as tk
import time

class SistemVisualisasiNQueens:
    def __init__(self, master_window, dimensi_papan=8, kecepatan_jeda=0.1):
        """
        Inisialisasi aplikasi komputasi, alokasi memori optimasi matematis, dan konfigurasi GUI.
        """
        self.master = master_window
        self.n = dimensi_papan
        self.kecepatan = kecepatan_jeda
        self.ukuran_sel_grafis = 60 # Besaran dimensi piksel kuadrat tunggal kanvas
        
        # Inisialisasi Register Status Memori Algoritma
        # Vektor dimensi tunggal untuk mereduksi alokasi memori matriks (Space O(N))
        self.board_state = [-1] * self.n 
        
        # Konstruksi Struktur Hash Set untuk komputasi filter constraint validasi O(1)
        self.set_kolom_terisi = set()
        self.set_diagonal_positif = set() # Penyimpan konstanta penjumlahan (Baris + Kolom)
        self.set_diagonal_negatif = set() # Penyimpan konstanta pengurangan (Baris - Kolom)

        # Pengaturan Konfigurasi Estetika Antarmuka (GUI) Tkinter
        self.master.title(f"Simulasi Visual Algoritma Backtracking : {self.n}-Queens Puzzle")
        dimensi_luas_piksel = self.n * self.ukuran_sel_grafis
        self.master.geometry(f"{dimensi_luas_piksel + 40}x{dimensi_luas_piksel + 120}")
        self.master.configure(bg="#1E1E1E") # Tema gelap
        self.master.resizable(False, False)
        
        # Panel Papan Indikator Logika Algoritma
        self.label_status_sistem = tk.Label(
            self.master, 
            text=" Mesin Algoritma Berada Dalam Posisi Idle. Menunggu Instruksi.", 
            font=("Consolas", 10, "bold"),
            bg="#1E1E1E",
            fg="#569CD6"
        )
        self.label_status_sistem.pack(pady=10)

        # Matriks Elemen Kanvas Representasi Papan Catur Geometris
        self.kanvas_papan = tk.Canvas(
            self.master, 
            width=dimensi_luas_piksel, 
            height=dimensi_luas_piksel,
            highlightthickness=3,
            highlightbackground="#4D4D4D"
        )
        self.kanvas_papan.pack()

        # Konstruksi Modul Saklar Eksekusi (Triggers)
        self.tombol_injeksi_pencarian = tk.Button(
            self.master, 
            text="Jalankan Komputasi Penelusuran Ruang Backtracking", 
            command=self.picu_mesin_pencari,
            font=("Consolas", 11, "bold"),
            bg="#007ACC",
            fg="#FFFFFF",
            activebackground="#005A9E",
            activeforeground="#FFFFFF",
            relief=tk.FLAT,
            padx=15,
            pady=8,
            cursor="hand2"
        )
        self.tombol_injeksi_pencarian.pack(pady=15)
        
        # Pemanggilan eksekusi awal fungsi perenderan menggambar papan perawan kosong
        self.render_ulang_visual_kanvas()

    def render_ulang_visual_kanvas(self):
        """
        Fungsi rutin instruksi mikro-prosesor grafis untuk mengonversi representasi logika array.
        """
        self.kanvas_papan.delete("all")
        
        # Pembangkitan lapisan tekstur algoritma grid catur papan berseling bayangan
        for baris in range(self.n):
            for kolom in range(self.n):
                # Komputasi matematis penentuan ganjil genap rotasi warna grid
                warna_grid = "#EBEDD0" if (baris + kolom) % 2 == 0 else "#739552"
                koordinat_x1 = kolom * self.ukuran_sel_grafis
                koordinat_y1 = baris * self.ukuran_sel_grafis
                koordinat_x2 = koordinat_x1 + self.ukuran_sel_grafis
                koordinat_y2 = koordinat_y1 + self.ukuran_sel_grafis
                
                self.kanvas_papan.create_rectangle(
                    koordinat_x1, koordinat_y1, koordinat_x2, koordinat_y2, 
                    fill=warna_grid, outline=""
                )

        # Proyeksi Bidak Ratu berdasarkan register penampung letak koordinat
        for baris in range(self.n):
            lokasi_kolom = self.board_state[baris]
            if lokasi_kolom != -1: # Filter validasi posisi terisi
                pusat_tengah_x = lokasi_kolom * self.ukuran_sel_grafis + (self.ukuran_sel_grafis // 2)
                pusat_tengah_y = baris * self.ukuran_sel_grafis + (self.ukuran_sel_grafis // 2)
                
                # Penginjeksian Unicode Karakter Ratu Catur Monokromatik
                self.kanvas_papan.create_text(
                    pusat_tengah_x, pusat_tengah_y, 
                    text="♛", 
                    font=("Segoe UI Symbol", int(self.ukuran_sel_grafis * 0.65), "bold"), 
                    fill="#1A1A1A"
                )
        
        # Update kanvas GUI menghindari 'Freezing' window
        self.master.update()

    def mesin_rekursi_n_queens(self, target_baris):
        """
        Mekanika pusat Algoritma Backtracking dengan struktur pemangkasan pohon status matematis O(1)
        """
        # Node Dasar Terminasi: Ambang konvergensi telah sukses tertembus
        if target_baris == self.n:
            return True

        # Translasi siklus perulangan ruang sampel
        for kandidat_kolom in range(self.n):
            
            # --- FASE FILTERING / PRUNING DINI O(1) ---
            if (kandidat_kolom in self.set_kolom_terisi or 
                (target_baris + kandidat_kolom) in self.set_diagonal_positif or 
                (target_baris - kandidat_kolom) in self.set_diagonal_negatif):
                continue 
            
            # --- FASE AKSI KOMITMEN MUTASI STATUS ---
            self.set_kolom_terisi.add(kandidat_kolom)
            self.set_diagonal_positif.add(target_baris + kandidat_kolom)
            self.set_diagonal_negatif.add(target_baris - kandidat_kolom)
            self.board_state[target_baris] = kandidat_kolom
            
            # Pengubahan String Sinyal GUI & Penghentian Sejenak Simulasi
            self.label_status_sistem.config(
                text=f"[*] Membangun Percabangan Node di Baris {target_baris}, Kolom {kandidat_kolom}",
                fg="#DCDCAA"
            )
            self.render_ulang_visual_kanvas()
            time.sleep(self.kecepatan) 

            # --- FASE PROPAGASI TUMPUKAN KEDALAMAN ---
            if self.mesin_rekursi_n_queens(target_baris + 1):
                return True 
                
            # --- FASE MUNDUR DAN KOREKSI PEMANGKASAN (BACKTRACK) ---
            self.label_status_sistem.config(
                text=f"[!] Anomali Dead End di Baris {target_baris}. Mengeksekusi Backtrack...",
                fg="#F44747"
            )
            
            # Delesi log identitas ratu dari memori
            self.set_kolom_terisi.remove(kandidat_kolom)
            self.set_diagonal_positif.remove(target_baris + kandidat_kolom)
            self.set_diagonal_negatif.remove(target_baris - kandidat_kolom)
            self.board_state[target_baris] = -1 
            
            # Render Ulang Skenario Pembatalan Ratu 
            self.render_ulang_visual_kanvas()
            time.sleep(self.kecepatan)

        return False

    def picu_mesin_pencari(self):
        """
        Delegator komando inisiasi perputaran mesin siklus penelusuran status.
        """
        self.tombol_injeksi_pencarian.config(state=tk.DISABLED, bg="#4D4D4D")
        
        # Prosedur Pembersihan Memori Sampah Register Himpunan 
        self.board_state = [-1] * self.n
        self.set_kolom_terisi.clear()
        self.set_diagonal_positif.clear()
        self.set_diagonal_negatif.clear()
        
        self.label_status_sistem.config(text="[+] Inisialisasi Pencarian Sub-Tree Berjalan...", fg="#4EC9B0")
        
        # Peluncuran instruksi iterasi awal
        status_konvergensi = self.mesin_rekursi_n_queens(0)
        
        # Pemrosesan Hasil Final Kembalian Logika Algoritma
        if status_konvergensi:
            self.label_status_sistem.config(
                text=" Konfigurasi Optimasi Kombinatorial Terpecahkan!", 
                fg="#4EC9B0"
            )
        else:
            self.label_status_sistem.config(
                text="[ GAGAL ] Parameter Ruang N tidak membuahkan satupun solusi tervalidasi.", 
                fg="#F44747"
            )
            
        self.tombol_injeksi_pencarian.config(state=tk.NORMAL, bg="#007ACC")


if __name__ == "__main__":
    komponen_dasar_akar = tk.Tk()
    
    # Injeksi kelas aplikasi utama - Dimensi matriks N=8 (Bisa diubah di sini)
    kerangka_sistem_aplikasi = SistemVisualisasiNQueens(komponen_dasar_akar, dimensi_papan=8, kecepatan_jeda=0.08)
    
    komponen_dasar_akar.mainloop()