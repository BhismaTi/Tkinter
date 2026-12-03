"""Formulir Identitas Mahasiswa - Praktikum Sesi 1 (Python Tkinter)."""

import tkinter as tk
from tkinter import ttk, messagebox

# Palet warna yang konsisten
BG = "#eef3fb"        # latar jendela
PRIMARY = "#1f4e99"   # judul dan tombol utama
DANGER = "#b53a3a"    # tombol keluar
TEXT = "#1d2433"
FONT = ("Arial", 10)

PRODI = ["Informatika", "Sistem Informasi", "Manajemen", "Akuntansi"]


def validasi(nama, nim):
    """Kembalikan pesan error, atau None jika nama dan NIM terisi."""
    if not nama.strip():
        return "Nama tidak boleh kosong."
    if not nim.strip():
        return "NIM tidak boleh kosong."
    return None


def format_hasil(nama, nim, prodi, alamat):
    return (f"Nama: {nama.strip()}\n"
            f"NIM: {nim.strip()}\n"
            f"Program Studi: {prodi or '-'}\n"
            f"Alamat: {alamat.strip() or '-'}")


root = tk.Tk()
root.title("Formulir Identitas Mahasiswa")
root.geometry("460x520")
root.configure(bg=BG)
root.resizable(False, False)

tk.Label(root, text="FORM IDENTITAS MAHASISWA", font=("Arial", 15, "bold"),
         bg=BG, fg=PRIMARY).pack(pady=15)

form = tk.Frame(root, bg=BG)
form.pack(pady=5)


def label(teks, baris, **kw):
    tk.Label(form, text=teks, font=FONT, bg=BG, fg=TEXT).grid(
        row=baris, column=0, sticky="nw", padx=(0, 10), pady=5, **kw)


label("Nama", 0)
nama = tk.Entry(form, width=30, font=FONT)
nama.grid(row=0, column=1, pady=5)

label("NIM", 1)
nim = tk.Entry(form, width=30, font=FONT)
nim.grid(row=1, column=1, pady=5)

label("Program Studi", 2)
prodi = ttk.Combobox(form, values=PRODI, state="readonly", width=27, font=FONT)
prodi.grid(row=2, column=1, pady=5)

label("Alamat", 3)
alamat = tk.Text(form, width=30, height=4, font=FONT, wrap="word")
alamat.grid(row=3, column=1, pady=5)

hasil = tk.Label(root, text="", font=FONT, bg="white", fg=TEXT, justify="left",
                 anchor="w", relief="groove", width=48, height=6, padx=8, pady=6)
hasil.pack(pady=10)


def simpan():
    pesan = validasi(nama.get(), nim.get())
    if pesan:
        messagebox.showwarning("Validasi", pesan)
        (nama if not nama.get().strip() else nim).focus_set()
        return
    hasil.config(text=format_hasil(nama.get(), nim.get(), prodi.get(),
                                   alamat.get("1.0", tk.END)))


def reset():
    nama.delete(0, tk.END)
    nim.delete(0, tk.END)
    prodi.set("")
    alamat.delete("1.0", tk.END)
    hasil.config(text="")
    nama.focus_set()


tombol = tk.Frame(root, bg=BG)
tombol.pack()
for teks, cmd, warna in (("Simpan", simpan, PRIMARY),
                         ("Reset", reset, "#5b6b86"),
                         ("Keluar", root.destroy, DANGER)):
    tk.Button(tombol, text=teks, command=cmd, bg=warna, fg="white",
              font=("Arial", 10, "bold"), width=9, relief="flat",
              activeforeground="white").pack(side="left", padx=5)

nama.focus_set()

if __name__ == "__main__":
    root.mainloop()
