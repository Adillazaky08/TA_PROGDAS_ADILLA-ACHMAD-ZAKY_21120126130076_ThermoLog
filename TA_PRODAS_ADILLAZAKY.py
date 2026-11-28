import tkinter as tk
from tkinter import ttk, messagebox

SATUAN_SUHU = ["Celcius", "Fahrenheit", "Kelvin", "Reamur"]  # Array pilihan satuan
MAX_RIWAYAT = 5  # Batas maksimal antrean (Queue)

riwayat_queue = []  # Struktur data Queue (FIFO) untuk menampilkan 5 riwayat terbaru
undo_stack = []     # Struktur data Stack (LIFO) untuk fitur Undo (batal input terakhir)


# ==========================================
# MODUL 4: FUNCTION DAN METHOD
# ==========================================
def konversi_ke_celcius(nilai, satuan_asal):
    """Mengubah semua satuan suhu ke Celcius terlebih dahulu sebagai patokan."""
    # MODUL 2: PENGKONDISIAN
    if satuan_asal == "Celcius":
        return nilai
    elif satuan_asal == "Fahrenheit":
        return (nilai - 32) * 5 / 9
    elif satuan_asal == "Kelvin":
        return nilai - 273.15
    elif satuan_asal == "Reamur":
        return nilai * 5 / 4


def konversi_dari_celcius(nilai_c, satuan_tujuan):
    """Mengubah suhu dari Celcius ke satuan tujuan yang dipilih."""
    if satuan_tujuan == "Celcius":
        return nilai_c
    elif satuan_tujuan == "Fahrenheit":
        return (nilai_c * 9 / 5) + 32
    elif satuan_tujuan == "Kelvin":
        return nilai_c + 273.15
    elif satuan_tujuan == "Reamur":
        return nilai_c * 4 / 5


def tentukan_kategori(nilai_c):
    """Menentukan status kondisi suhu berdasarkan skala Celcius."""
    if nilai_c < 20:
        return "Dingin", "#2563EB"      # Biru
    elif 20 <= nilai_c <= 30:
        return "Normal", "#16A34A"      # Hijau
    else:
        return "Panas", "#DC2626"       # Merah


def proses_konversi():
    """Fungsi utama saat tombol Konversi ditekan."""
    input_teks = entry_suhu.get().strip()

    # Validasi input kosong atau bukan angka
    if input_teks == "":
        messagebox.showwarning("Peringatan", "Masukkan angka suhu terlebih dahulu!")
        return

    try:
        nilai_awal = float(input_teks)
    except ValueError:
        messagebox.showerror("Error", "Input harus berupa angka (gunakan titik untuk desimal)!")
        return

    asal = combo_asal.get()
    tujuan = combo_tujuan.get()

    # Hitung konversi
    suhu_celcius = konversi_ke_celcius(nilai_awal, asal)
    hasil_akhir = konversi_dari_celcius(suhu_celcius, tujuan)
    kategori, warna = tentukan_kategori(suhu_celcius)

    # Tampilkan hasil ke layar GUI
    teks_hasil = f"{hasil_akhir:.2f} °{tujuan[0]}"
    label_hasil.config(text=teks_hasil, fg=warna)
    label_status.config(text=f"Kategori Suhu: {kategori}", fg=warna)

    # ==========================================
    # MODUL 5: STRUKTUR DATA STACK DAN QUEUE
    # ==========================================
    catatan = f"{nilai_awal:.2f} {asal}  ➔  {hasil_akhir:.2f} {tujuan}  [{kategori}]"

    # 1. Operasi STACK (Push): Simpan ke tumpukan Undo
    undo_stack.append(catatan)

    # 2. Operasi QUEUE (Enqueue & Dequeue): Maksimal 5 riwayat terbaru
    if len(riwayat_queue) >= MAX_RIWAYAT:
        riwayat_queue.pop(0)  # Dequeue: Hapus data paling lama (indeks ke-0)
    riwayat_queue.append(catatan)  # Enqueue: Tambah data baru di belakang

    perbarui_tampilan_riwayat()


def undo_riwayat():
    """Menghapus catatan terakhir menggunakan prinsip LIFO (Stack)."""
    if len(undo_stack) == 0:
        messagebox.showinfo("Info", "Tidak ada riwayat yang bisa di-Undo.")
        return

    # Operasi STACK (Pop): Ambil dan hapus data paling atas/terakhir
    data_dihapus = undo_stack.pop()

    # Sinkronkan penghapusan pada Queue
    if data_dihapus in riwayat_queue:
        riwayat_queue.remove(data_dihapus)

    label_hasil.config(text="-", fg="#1E293B")
    label_status.config(text="Catatan terakhir berhasil dibatalkan (Undo)", fg="#64748B")
    perbarui_tampilan_riwayat()


def perbarui_tampilan_riwayat():
    """Menampilkan isi Queue ke kotak riwayat menggunakan perulangan."""
    listbox_riwayat.delete(0, tk.END)

    # MODUL 3: PERULANGAN
    for nomor, item in enumerate(riwayat_queue, start=1):
        listbox_riwayat.insert(tk.END, f"{nomor}. {item}")


def reset_semua():
    """Mengosongkan seluruh input, Stack, dan Queue."""
    entry_suhu.delete(0, tk.END)
    undo_stack.clear()
    riwayat_queue.clear()
    listbox_riwayat.delete(0, tk.END)
    label_hasil.config(text="-", fg="#1E293B")
    label_status.config(text="Kategori Suhu: -", fg="#64748B")


# ==========================================
# MODUL 6: GUI PROGRAMMING (TKINTER)
# ==========================================
root = tk.Tk()
root.title("ThermoLog - Konverter & Pencatat Suhu")
root.geometry("460x500")
root.resizable(False, False)
root.configure(bg="#F8FAFC")

# Header
frame_header = tk.Frame(root, bg="#1E3A8A", pady=14)
frame_header.pack(fill="x")

tk.Label(
    frame_header, text="THERMOLOG", font=("Segoe UI", 16, "bold"),
    bg="#1E3A8A", fg="white"
).pack()
tk.Label(
    frame_header, text="Aplikasi Konverter Suhu & Riwayat Pengukuran",
    font=("Segoe UI", 9), bg="#1E3A8A", fg="#CBD5E1"
).pack()

# Frame Input
frame_input = tk.Frame(root, bg="#F8FAFC", padx=25, pady=15)
frame_input.pack(fill="x")

tk.Label(frame_input, text="Masukkan Nilai Suhu:", font=("Segoe UI", 10, "bold"), bg="#F8FAFC").grid(row=0, column=0, sticky="w", pady=5)
entry_suhu = tk.Entry(frame_input, font=("Segoe UI", 11), width=22, bd=2, relief="groove")
entry_suhu.grid(row=0, column=1, pady=5, padx=(10, 0))

tk.Label(frame_input, text="Dari Satuan:", font=("Segoe UI", 10), bg="#F8FAFC").grid(row=1, column=0, sticky="w", pady=5)
combo_asal = ttk.Combobox(frame_input, values=SATUAN_SUHU, state="readonly", width=20, font=("Segoe UI", 10))
combo_asal.current(0)  # Default: Celcius
combo_asal.grid(row=1, column=1, pady=5, padx=(10, 0))

tk.Label(frame_input, text="Ke Satuan:", font=("Segoe UI", 10), bg="#F8FAFC").grid(row=2, column=0, sticky="w", pady=5)
combo_tujuan = ttk.Combobox(frame_input, values=SATUAN_SUHU, state="readonly", width=20, font=("Segoe UI", 10))
combo_tujuan.current(1)  # Default: Fahrenheit
combo_tujuan.grid(row=2, column=1, pady=5, padx=(10, 0))

# Frame Tombol
frame_tombol = tk.Frame(root, bg="#F8FAFC", pady=5)
frame_tombol.pack()

btn_konversi = tk.Button(
    frame_tombol, text="Konversi", font=("Segoe UI", 10, "bold"),
    bg="#2563EB", fg="white", width=11, cursor="hand2", command=proses_konversi
)
btn_konversi.grid(row=0, column=0, padx=5)

btn_undo = tk.Button(
    frame_tombol, text="Undo (Stack)", font=("Segoe UI", 10),
    bg="#F59E0B", fg="white", width=11, cursor="hand2", command=undo_riwayat
)
btn_undo.grid(row=0, column=1, padx=5)

btn_reset = tk.Button(
    frame_tombol, text="Reset", font=("Segoe UI", 10),
    bg="#64748B", fg="white", width=9, cursor="hand2", command=reset_semua
)
btn_reset.grid(row=0, column=2, padx=5)

# Frame Hasil Konversi
frame_hasil = tk.Frame(root, bg="white", bd=1, relief="solid", padx=15, pady=10)
frame_hasil.pack(fill="x", padx=25, pady=10)

label_hasil = tk.Label(frame_hasil, text="-", font=("Segoe UI", 20, "bold"), bg="white", fg="#1E293B")
label_hasil.pack()

label_status = tk.Label(frame_hasil, text="Kategori Suhu: -", font=("Segoe UI", 10), bg="white", fg="#64748B")
label_status.pack()

# Frame Riwayat (Queue)
frame_riwayat = tk.Frame(root, bg="#F8FAFC", padx=25, pady=5)
frame_riwayat.pack(fill="both", expand=True)

tk.Label(
    frame_riwayat, text="Riwayat Pengukuran Terbaru (Queue - Maks 5 Data):",
    font=("Segoe UI", 9, "bold"), bg="#F8FAFC", fg="#334155"
).pack(anchor="w")

listbox_riwayat = tk.Listbox(frame_riwayat, font=("Consolas", 9), height=6, bd=1, relief="solid")
listbox_riwayat.pack(fill="both", expand=True, pady=(4, 15))

root.mainloop()