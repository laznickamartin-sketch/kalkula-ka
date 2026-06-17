import tkinter as tk
from tkinter import font as tkfont

class Kalkulacka:
    def __init__(self, root):
        self.root = root
        self.root.title("Kalkulačka")
        self.root.resizable(False, False)
        self.root.configure(bg="#1a1a2e")

        self.vyraz = ""
        self.novy_vstup = False

        # Display
        display_frame = tk.Frame(root, bg="#1a1a2e", pady=10, padx=10)
        display_frame.pack(fill="x")

        self.history_var = tk.StringVar(value="")
        self.history_label = tk.Label(
            display_frame,
            textvariable=self.history_var,
            font=("Segoe UI", 11),
            fg="#888888",
            bg="#1a1a2e",
            anchor="e",
            height=1
        )
        self.history_label.pack(fill="x")

        self.display_var = tk.StringVar(value="0")
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=("Segoe UI", 36, "bold"),
            fg="#ffffff",
            bg="#1a1a2e",
            anchor="e",
            height=2
        )
        self.display.pack(fill="x")

        # Tlačítka
        btn_frame = tk.Frame(root, bg="#1a1a2e", padx=8, pady=4)
        btn_frame.pack()

        tlacitka = [
            ("C",   "#e94560", "#ffffff", 0, 0),
            ("±",   "#2d2d44", "#ffffff", 0, 1),
            ("%",   "#2d2d44", "#ffffff", 0, 2),
            ("÷",   "#f5a623", "#ffffff", 0, 3),
            ("7",   "#252540", "#ffffff", 1, 0),
            ("8",   "#252540", "#ffffff", 1, 1),
            ("9",   "#252540", "#ffffff", 1, 2),
            ("×",   "#f5a623", "#ffffff", 1, 3),
            ("4",   "#252540", "#ffffff", 2, 0),
            ("5",   "#252540", "#ffffff", 2, 1),
            ("6",   "#252540", "#ffffff", 2, 2),
            ("−",   "#f5a623", "#ffffff", 2, 3),
            ("1",   "#252540", "#ffffff", 3, 0),
            ("2",   "#252540", "#ffffff", 3, 1),
            ("3",   "#252540", "#ffffff", 3, 2),
            ("+",   "#f5a623", "#ffffff", 3, 3),
            ("0",   "#252540", "#ffffff", 4, 0),
            (".",   "#252540", "#ffffff", 4, 1),
            ("⌫",   "#2d2d44", "#ffffff", 4, 2),
            ("=",   "#e94560", "#ffffff", 4, 3),
        ]

        for (text, bg, fg, row, col) in tlacitka:
            btn = tk.Button(
                btn_frame,
                text=text,
                font=("Segoe UI", 18, "bold"),
                bg=bg,
                fg=fg,
                activebackground=self._lighten(bg),
                activeforeground=fg,
                relief="flat",
                bd=0,
                width=4,
                height=2,
                cursor="hand2",
                command=lambda t=text: self.stisk(t)
            )
            btn.grid(row=row, column=col, padx=5, pady=5, sticky="nsew")

        # Klávesnice
        self.root.bind("<Key>", self.klavesnice)

    def _lighten(self, hex_color):
        try:
            r = int(hex_color[1:3], 16)
            g = int(hex_color[3:5], 16)
            b = int(hex_color[5:7], 16)
            r = min(255, r + 40)
            g = min(255, g + 40)
            b = min(255, b + 40)
            return f"#{r:02x}{g:02x}{b:02x}"
        except:
            return hex_color

    def stisk(self, znak):
        if znak == "C":
            self.vyraz = ""
            self.display_var.set("0")
            self.history_var.set("")
            self.novy_vstup = False

        elif znak == "⌫":
            if self.vyraz:
                self.vyraz = self.vyraz[:-1]
                self.display_var.set(self.vyraz if self.vyraz else "0")

        elif znak == "=":
            if self.vyraz:
                try:
                    vyraz_calc = self.vyraz.replace("×", "*").replace("÷", "/").replace("−", "-")
                    vysledek = eval(vyraz_calc)
                    if isinstance(vysledek, float) and vysledek.is_integer():
                        vysledek = int(vysledek)
                    self.history_var.set(self.vyraz + " =")
                    self.display_var.set(str(vysledek))
                    self.vyraz = str(vysledek)
                    self.novy_vstup = True
                except:
                    self.display_var.set("Chyba")
                    self.vyraz = ""

        elif znak == "±":
            try:
                val = float(self.vyraz or "0")
                val = -val
                if val == int(val):
                    val = int(val)
                self.vyraz = str(val)
                self.display_var.set(self.vyraz)
            except:
                pass

        elif znak == "%":
            try:
                val = float(self.vyraz or "0") / 100
                if val == int(val):
                    val = int(val)
                self.vyraz = str(val)
                self.display_var.set(self.vyraz)
            except:
                pass

        else:
            if self.novy_vstup and znak not in "×÷−+":
                self.vyraz = ""
                self.novy_vstup = False
            self.vyraz += znak
            self.display_var.set(self.vyraz)

    def klavesnice(self, event):
        mapa = {
            "0":"0","1":"1","2":"2","3":"3","4":"4",
            "5":"5","6":"6","7":"7","8":"8","9":"9",
            "+":"+","-":"−","*":"×","/":"÷",".":".",
            "Return":"=","BackSpace":"⌫","Escape":"C",
            "percent":"%"
        }
        if event.keysym in mapa:
            self.stisk(mapa[event.keysym])
        elif event.char in mapa:
            self.stisk(mapa[event.char])

if __name__ == "__main__":
    root = tk.Tk()
    app = Kalkulacka(root)
    root.mainloop()
