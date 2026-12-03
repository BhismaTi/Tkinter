"""Aplikasi Pendaftaran Kegiatan Mahasiswa.

Praktikum Sesi 11 - Advanced Widgets dan Event Handling (Python Tkinter).
"""

import tkinter as tk
from tkinter import ttk, messagebox

PROGRAM_STUDI = [
    "Teknik Informatika",
    "Sistem Informasi",
    "Teknik Elektro",
    "Manajemen",
    "Akuntansi",
    "Desain Komunikasi Visual",
]
KEGIATAN = ["Seminar Teknologi", "Workshop Python", "Lomba Coding", "Bakti Sosial"]


# ---------------------------------------------------------------------------
# Logika (dipisahkan dari GUI agar mudah diuji)
# ---------------------------------------------------------------------------
def validasi_form(nama, prodi, kegiatan):
    """Kembalikan pesan error (str) jika form tidak valid, atau None jika valid."""
    if not nama.strip():
        return "Nama tidak boleh kosong."
    if not prodi:
        return "Program studi harus dipilih."
    if not kegiatan:
        return "Pilih minimal satu kegiatan."
    return None


def buat_ringkasan(nama, prodi, gender, kegiatan, alasan):
    """Susun teks ringkasan pendaftaran."""
    daftar = "\n".join(f"  - {k}" for k in kegiatan)
    return (
        "=== RINGKASAN PENDAFTARAN ===\n"
        f"Nama           : {nama.strip()}\n"
        f"Program Studi  : {prodi}\n"
        f"Jenis Kelamin  : {gender}\n"
        f"Kegiatan       :\n{daftar}\n"
        f"Alasan         : {alasan.strip() or '-'}\n"
    )


# ---------------------------------------------------------------------------
# Antarmuka
# ---------------------------------------------------------------------------
class AplikasiPendaftaran:
    def __init__(self, root):
        self.root = root
        root.title("Pendaftaran Kegiatan Mahasiswa")
        root.resizable(False, False)

        self.var_nama = tk.StringVar()
        self.var_prodi = tk.StringVar()
        self.var_gender = tk.StringVar(value="Laki-laki")
        self.var_kegiatan = {k: tk.BooleanVar() for k in KEGIATAN}

        self._buat_menu()
        self._buat_form()
        self._buat_info()

        # Event keyboard: Enter menjalankan Submit, Escape mereset form.
        root.bind("<Return>", self._on_enter)
        root.bind("<Escape>", lambda e: self.reset())
        self.entry_nama.focus_set()

    # ----- Menu -----------------------------------------------------------
    def _buat_menu(self):
        menubar = tk.Menu(self.root)

        menu_file = tk.Menu(menubar, tearoff=0)
        menu_file.add_command(label="Reset", command=self.reset)
        menu_file.add_separator()
        menu_file.add_command(label="Keluar", command=self.keluar, accelerator="Alt+F4")
        menubar.add_cascade(label="File", menu=menu_file)

        menu_bantuan = tk.Menu(menubar, tearoff=0)
        menu_bantuan.add_command(label="Tentang Aplikasi", command=self.tampilkan_about)
        menubar.add_cascade(label="Bantuan", menu=menu_bantuan)

        self.root.config(menu=menubar)

    # ----- Form input -----------------------------------------------------
    def _buat_form(self):
        frame = ttk.LabelFrame(self.root, text="Formulir Pendaftaran", padding=10)
        frame.grid(row=0, column=0, padx=10, pady=10, sticky="n")

        # Nama (Entry)
        ttk.Label(frame, text="Nama").grid(row=0, column=0, sticky="w", pady=3)
        self.entry_nama = ttk.Entry(frame, textvariable=self.var_nama, width=32)
        self.entry_nama.grid(row=0, column=1, sticky="w", pady=3)

        # Program studi (Combobox)
        ttk.Label(frame, text="Program Studi").grid(row=1, column=0, sticky="w", pady=3)
        self.combo_prodi = ttk.Combobox(
            frame, textvariable=self.var_prodi, values=PROGRAM_STUDI,
            state="readonly", width=30,
        )
        self.combo_prodi.grid(row=1, column=1, sticky="w", pady=3)

        # Jenis kelamin (Radiobutton)
        ttk.Label(frame, text="Jenis Kelamin").grid(row=2, column=0, sticky="w", pady=3)
        frame_gender = ttk.Frame(frame)
        frame_gender.grid(row=2, column=1, sticky="w")
        for teks in ("Laki-laki", "Perempuan"):
            ttk.Radiobutton(
                frame_gender, text=teks, value=teks, variable=self.var_gender
            ).pack(side="left", padx=(0, 12))

        # Kegiatan (Checkbutton) + Listbox pilihan kegiatan
        ttk.Label(frame, text="Kegiatan").grid(row=3, column=0, sticky="nw", pady=3)
        frame_keg = ttk.Frame(frame)
        frame_keg.grid(row=3, column=1, sticky="w")
        for k in KEGIATAN:
            ttk.Checkbutton(
                frame_keg, text=k, variable=self.var_kegiatan[k],
                command=self._perbarui_listbox,
            ).pack(anchor="w")

        ttk.Label(frame, text="Kegiatan Dipilih").grid(row=4, column=0, sticky="nw", pady=3)
        self.listbox = tk.Listbox(frame, height=4, width=34, exportselection=False)
        self.listbox.grid(row=4, column=1, sticky="w", pady=3)

        # Alasan (Text)
        ttk.Label(frame, text="Alasan").grid(row=5, column=0, sticky="nw", pady=3)
        self.text_alasan = tk.Text(frame, width=32, height=4, wrap="word")
        self.text_alasan.grid(row=5, column=1, sticky="w", pady=3)

        # Tombol Submit dan Reset
        frame_btn = ttk.Frame(frame)
        frame_btn.grid(row=6, column=0, columnspan=2, pady=(10, 0))
        ttk.Button(frame_btn, text="Submit", command=self.submit).pack(side="left", padx=5)
        ttk.Button(frame_btn, text="Reset", command=self.reset).pack(side="left", padx=5)

    # ----- Area informasi -------------------------------------------------
    def _buat_info(self):
        frame = ttk.LabelFrame(self.root, text="Ringkasan Pendaftaran", padding=10)
        frame.grid(row=0, column=1, padx=(0, 10), pady=10, sticky="n")
        self.text_info = tk.Text(frame, width=42, height=18, state="disabled", wrap="word")
        self.text_info.pack()

    def _set_info(self, teks):
        self.text_info.config(state="normal")
        self.text_info.delete("1.0", "end")
        self.text_info.insert("1.0", teks)
        self.text_info.config(state="disabled")

    # ----- Aksi -----------------------------------------------------------
    def _kegiatan_terpilih(self):
        return [k for k in KEGIATAN if self.var_kegiatan[k].get()]

    def _perbarui_listbox(self):
        self.listbox.delete(0, "end")
        for k in self._kegiatan_terpilih():
            self.listbox.insert("end", k)

    def _on_enter(self, event):
        # Di dalam kolom Text, Enter tetap membuat baris baru.
        if event.widget is self.text_alasan:
            return
        self.submit()

    def submit(self):
        nama = self.var_nama.get()
        prodi = self.var_prodi.get()
        kegiatan = self._kegiatan_terpilih()

        error = validasi_form(nama, prodi, kegiatan)
        if error:
            messagebox.showwarning("Validasi", error)
            if not nama.strip():
                self.entry_nama.focus_set()
            return

        alasan = self.text_alasan.get("1.0", "end")
        self._set_info(buat_ringkasan(nama, prodi, self.var_gender.get(), kegiatan, alasan))
        messagebox.showinfo("Berhasil", f"Pendaftaran atas nama {nama.strip()} berhasil!")

    def reset(self):
        self.var_nama.set("")
        self.var_prodi.set("")
        self.var_gender.set("Laki-laki")
        for var in self.var_kegiatan.values():
            var.set(False)
        self.text_alasan.delete("1.0", "end")
        self._perbarui_listbox()
        self._set_info("")
        self.entry_nama.focus_set()

    def keluar(self):
        if messagebox.askyesno("Keluar", "Yakin ingin keluar dari aplikasi?"):
            self.root.destroy()

    def tampilkan_about(self):
        win = tk.Toplevel(self.root)
        win.title("Tentang Aplikasi")
        win.resizable(False, False)
        win.transient(self.root)
        win.grab_set()
        ttk.Label(
            win, justify="center", padding=20,
            text="Pendaftaran Kegiatan Mahasiswa\nVersi 1.0\n\n"
                 "Praktikum Tkinter - Sesi 11\nAdvanced Widgets dan Event Handling",
        ).pack()
        ttk.Button(win, text="Tutup", command=win.destroy).pack(pady=(0, 15))


def main():
    root = tk.Tk()
    AplikasiPendaftaran(root)
    root.mainloop()


if __name__ == "__main__":
    main()
