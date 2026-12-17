
import tkinter as tk
from tkinter import messagebox
import random
import statistics
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg


# ==========================================
# 1. GLOBALNE PREMENNE
# ==========================================

teploty = []


# ==========================================
# 2. MATEMATICKY VZOREC
# ==========================================

def vypocitaj_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


# ==========================================
# 3. GENEROVANIE NAHODNYCH HODNOT
# ==========================================

def generuj_hodnoty():

    global teploty

    # Generovanie 50 nahodnych teplot
    teploty = [
        round(random.uniform(-10, 40), 2)
        for i in range(50)
    ]

    zobraz_statistiky()
    zobraz_graf()


# ==========================================
# 4. PRACA S POLY HODNOT
# ==========================================

def zobraz_statistiky():

    if len(teploty) == 0:
        return

    # Priemer
    priemer = statistics.mean(teploty)

    # Minimum
    minimum = min(teploty)

    # Maximum
    maximum = max(teploty)

    # Zoradenie hodnot
    zoradene = sorted(teploty)

    # Zobrazenie vysledkov
    statistiky_label.config(
        text=
        f"Pocet hodnot: {len(teploty)}\n"
        f"Priemerna teplota: {priemer:.2f} °C\n"
        f"Minimalna teplota: {minimum:.2f} °C\n"
        f"Maximalna teplota: {maximum:.2f} °C\n"
        f"Najmensich 5 hodnot: {zoradene[:5]}"
    )


# ==========================================
# 5. VYPOCET PRE LUBOVOLNE CISLO
# ==========================================

def vypocitaj():

    try:

        celsius = float(vstup.get().replace(",", "."))

        fahrenheit = vypocitaj_fahrenheit(celsius)

        vysledok_label.config(
            text=f"{celsius:.2f} °C = {fahrenheit:.2f} °F"
        )

    except ValueError:

        messagebox.showerror(
            "Chyba",
            "Zadaj platne cislo!"
        )


# ==========================================
# 6. VYTVORENIE GRAFU
# ==========================================

def zobraz_graf():

    if len(teploty) == 0:
        return

    # Vypocet Fahrenheit pre vsetky hodnoty
    fahrenheit = [
        vypocitaj_fahrenheit(t)
        for t in teploty
    ]

    # Odstranenie stareho grafu
    for widget in graf_frame.winfo_children():
        widget.destroy()

    # Vytvorenie grafu
    fig, ax = plt.subplots(figsize=(8, 4))

    ax.plot(
        teploty,
        label="Povodne hodnoty (°C)",
        marker="o"
    )

    ax.plot(
        fahrenheit,
        label="Vypocitane hodnoty (°F)",
        marker="x"
    )

    ax.set_title("Porovnanie teplot")
    ax.set_xlabel("Poradie hodnoty")
    ax.set_ylabel("Teplota")
    ax.legend()
    ax.grid(True)

    fig.tight_layout()

    # Zobrazenie grafu v Tkinter
    canvas = FigureCanvasTkAgg(
        fig,
        master=graf_frame
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill=tk.BOTH,
        expand=True
    )

    plt.close(fig)


# ==========================================
# 7. GRAFICKE ROZHRANIE
# ==========================================

okno = tk.Tk()

okno.title("Kalkulacka teplot")
okno.geometry("900x750")

okno.configure(bg="#F0F0F0")


# NADPIS

nadpis = tk.Label(
    okno,
    text="KALKULACKA TEPLOT",
    font=("Arial", 22, "bold"),
    bg="#F0F0F0"
)

nadpis.pack(pady=15)


# VSTUPNE POLE

vstup_label = tk.Label(
    okno,
    text="Zadaj teplotu v stupnoch Celsius:",
    font=("Arial", 12),
    bg="#F0F0F0"
)

vstup_label.pack()

vstup = tk.Entry(
    okno,
    font=("Arial", 12),
    width=20
)

vstup.pack(pady=5)


# TLACIDLO VYPOCET

tlacidlo_vypocet = tk.Button(
    okno,
    text="Vypocitat Fahrenheit",
    font=("Arial", 11),
    command=vypocitaj,
    bg="#4CAF50",
    fg="white"
)

tlacidlo_vypocet.pack(pady=8)


# VYSLEDOK VYPOCTU

vysledok_label = tk.Label(
    okno,
    text="Vysledok sa zobrazi tu",
    font=("Arial", 13, "bold"),
    bg="#F0F0F0"
)

vysledok_label.pack(pady=5)


# TLACIDLO GENEROVANIE

tlacidlo_generovanie = tk.Button(
    okno,
    text="Generovat 50 nahodnych hodnot",
    font=("Arial", 11, "bold"),
    command=generuj_hodnoty,
    bg="#2196F3",
    fg="white"
)

tlacidlo_generovanie.pack(pady=10)


# STATISTIKY

statistiky_label = tk.Label(
    okno,
    text="Statistiky sa zobrazia tu",
    font=("Arial", 11),
    bg="#F0F0F0",
    justify="left"
)

statistiky_label.pack(pady=10)


# PRIESTOR PRE GRAF

graf_frame = tk.Frame(okno, bg="white")

graf_frame.pack(
    fill=tk.BOTH,
    expand=True,
    padx=15,
    pady=10
)


# ==========================================
# 8. SPUSTENIE APLIKACIE
# ==========================================

generuj_hodnoty()

okno.mainloop()
