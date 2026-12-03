# Praktikum Tkinter Sesi 11 - Pendaftaran Kegiatan Mahasiswa

**Nama:** ...  **NIM:** ...  **Kelas:** ...

## Tujuan

Membangun aplikasi GUI dengan Python Tkinter yang memanfaatkan berbagai widget,
event handling, validasi input, menu, dan dialog.

## Fitur

- **Entry** untuk nama, **Combobox** untuk program studi, **Radiobutton** untuk jenis kelamin.
- **Checkbutton** untuk memilih kegiatan; pilihan tampil langsung di **Listbox**.
- **Text** untuk alasan mengikuti kegiatan.
- Tombol **Submit** dan **Reset**; ringkasan pendaftaran tampil di area informasi.
- **Validasi**: nama tidak boleh kosong, program studi dan minimal satu kegiatan harus dipilih.
- **Messagebox** untuk peringatan validasi, notifikasi berhasil, dan konfirmasi keluar.
- Menu **File** (Reset, Keluar) dan menu **Bantuan** (Tentang Aplikasi) yang membuka jendela **Toplevel**.
- Event keyboard: **Enter** = Submit (kecuali saat mengetik di kolom Alasan), **Esc** = Reset.
- Tata letak memakai `Frame`/`LabelFrame` dengan geometry manager `grid` dan `pack`.

## Cara Menjalankan

Membutuhkan Python 3.8+ (Tkinter sudah termasuk pada instalasi Python standar;
di Linux Debian/Ubuntu: `sudo apt install python3-tk`).

```bash
python main.py
```

## Screenshot

![Screenshot aplikasi](screenshot.png)

> Ganti `screenshot.png` dengan tangkapan layar aplikasi yang sedang berjalan.
