
import tkinter as tk
from tkinter import messagebox
from operations import calculate

# Membuat jendela aplikasi
root = tk.Tk()
root.title("Kalkulator Sederhana")
root.geometry("350x480")
root.resizable(False, False)
root.configure(bg="#202020")

# Variabel layar
expression = ""

display = tk.Entry(
    root,
    font=("Arial", 25),
    justify="right",
    bd=0,
    bg="#303030",
    fg="white"
)
display.pack(fill="x", padx=15, pady=20, ipady=15)


def tekan(nilai):
    display.insert(tk.END, nilai)


def hapus():
    display.delete(0, tk.END)


def hitung():
    try:
        teks = display.get()
        operator = None

        for op in ["+", "-", "*", "/"]:
            if op in teks[1:]:
                operator = op
                break

        if operator is None:
            return

        bagian = teks.split(operator)
        angka1 = float(bagian[0])
        angka2 = float(bagian[1])

        hasil = calculate(angka1, operator, angka2)

        display.delete(0, tk.END)
        display.insert(0, str(hasil))

    except ZeroDivisionError as e:
        messagebox.showerror("Error", str(e))
        hapus()
    except (ValueError, IndexError):
        messagebox.showerror("Error", "Input tidak valid!")
        hapus()


# Tombol kalkulator
tombol = [
    ("7", "8", "9", "/"),
    ("4", "5", "6", "*"),
    ("1", "2", "3", "-"),
    ("C", "0", "=", "+")
]

frame = tk.Frame(root, bg="#202020")
frame.pack(expand=True, fill="both", padx=10, pady=5)

for i, baris in enumerate(tombol):
    for j, nilai in enumerate(baris):

        if nilai == "C":
            perintah = hapus
        elif nilai == "=":
            perintah = hitung
        else:
            perintah = lambda x=nilai: tekan(x)

        warna = "#ff9500" if nilai in ["+", "-", "*", "/", "="] else "#404040"

        tombol_gui = tk.Button(
            frame,
            text=nilai,
            font=("Arial", 20, "bold"),
            bg=warna,
            fg="white",
            bd=0,
            command=perintah
        )

        tombol_gui.grid(
            row=i,
            column=j,
            sticky="nsew",
            padx=4,
            pady=4
        )

for i in range(4):
    frame.rowconfigure(i, weight=1)
    frame.columnconfigure(i, weight=1)

# Menjalankan aplikasi
root.mainloop()