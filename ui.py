import tkinter as tk
from config import GLAVNI_NASLOV, FONT_EKRAN, FONT_DUGMICI, BOJA_POZADINE, BOJA_DUGMETA
from utils import izracunaj_izraz

class KalkulatorUI:
    def __init__(self, master):
        self.master = master
        master.title(GLAVNI_NASLOV)
        master.configure(bg=BOJA_POZADINE)

        # Ekran za prikaz
        self.ekran = tk.Entry(master, font=FONT_EKRAN, borderwidth=5, relief="flat", justify='right')
        self.ekran.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

        # Lista dugmića
        dugmici = [
            '7', '8', '9', '/',
            '4', '5', '6', '*',
            '1', '2', '3', '-',
            'C', '0', '=', '+'
        ]

        # Pravljenje dugmića kroz petlju
        red = 1
        kolona = 0
        for tekst in dugmici:
            taster = tk.Button(master, text=tekst, width=5, height=2, font=FONT_DUGMICI,
                               bg=BOJA_DUGMETA, command=lambda t=tekst: self.klik(t))
            taster.grid(row=red, column=kolona, padx=5, pady=5)
            kolona += 1
            if kolona > 3:
                kolona = 0
                red += 1

    def klik(self, taster):
        trenutno = self.ekran.get()
        
        if taster == "=":
            rezultat = izracunaj_izraz(trenutno)
            self.ekran.delete(0, tk.END)
            self.ekran.insert(0, rezultat)
        elif taster == "C":
            self.ekran.delete(0, tk.END)
        else:
            self.ekran.insert(tk.END, taster)

def pokreni_ui():
    root = tk.Tk()
    aplikacija = KalkulatorUI(root)
    root.mainloop()