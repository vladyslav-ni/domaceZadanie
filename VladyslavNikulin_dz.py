import tkinter as tk
import random

# Константа гравитационного ускорения g [m/s^2] для силы притяжения Fg = m * g
GRAVITACNE_G = 9.81

# Глобальные списки исходных и вычисленных значений
vstupne_hodnoty = []
vypocitane_hodnoty = []


def vykreslit_graf():
    # Очищаем холст перед перерисовкой
    platno.delete("all")

    sirka = 520
    vyska = 420
    okraj_lavy = 55
    okraj_pravy = 25
    okraj_horny = 35
    okraj_dolny = 45

    graf_sirka = sirka - okraj_lavy - okraj_pravy
    graf_vyska = vyska - okraj_horny - okraj_dolny

    # Заголовок графика
    platno.create_text(
        sirka // 2, 16,
        text="Porovnanie: hmotnosť m [kg] vs. gravitačná sila Fg [N]",
        font=("Arial", 10, "bold"),
        fill="#222222"
    )

    # Оси X и Y
    platno.create_line(okraj_lavy, okraj_horny, okraj_lavy, vyska - okraj_dolny, width=2, fill="#333333")
    platno.create_line(okraj_lavy, vyska - okraj_dolny, sirka - okraj_pravy, vyska - okraj_dolny, width=2, fill="#333333")

    # Максимальное значение для масштабирования оси Y (с запасом 5%)
    max_y = max(vypocitane_hodnoty) * 1.05
    if max_y == 0:
        max_y = 1

    # Горизонтальная сетка и подписи значений по оси Y (5 делений)
    for krok in range(6):
        hodnota_y = round((max_y / 5) * krok, 1)
        y = (vyska - okraj_dolny) - (krok / 5) * graf_vyska
        platno.create_line(okraj_lavy, y, sirka - okraj_pravy, y, fill="#e0e0e0", dash=(3, 3))
        platno.create_text(okraj_lavy - 8, y, text=str(hodnota_y), anchor="e", font=("Arial", 8))

    # Подписи по оси X (индексы от 1 до 50)
    pocet = len(vstupne_hodnoty)
    for i in range(0, pocet, 5):
        x = okraj_lavy + (i / (pocet - 1)) * graf_sirka
        platno.create_line(x, vyska - okraj_dolny, x, vyska - okraj_dolny + 5, fill="#333333")
        platno.create_text(x, vyska - okraj_dolny + 15, text=str(i + 1), font=("Arial", 8))

    platno.create_text(sirka // 2, vyska - 12, text="Poradie hodnoty (1 – 50)", font=("Arial", 9))

    # Вычисляем координаты точек для обоих графиков
    body_m = []
    body_fg = []

    for i in range(pocet):
        x = okraj_lavy + (i / (pocet - 1)) * graf_sirka
        y_m = (vyska - okraj_dolny) - (vstupne_hodnoty[i] / max_y) * graf_vyska
        y_fg = (vyska - okraj_dolny) - (vypocitane_hodnoty[i] / max_y) * graf_vyska

        body_m.append((x, y_m))
        body_fg.append((x, y_fg))

    # Рисуем линии для исходных значений m (синяя) и вычисленных Fg (красная)
    for i in range(pocet - 1):
        platno.create_line(body_m[i][0], body_m[i][1], body_m[i + 1][0], body_m[i + 1][1], fill="#1a5fb4", width=2)
        platno.create_line(body_fg[i][0], body_fg[i][1], body_fg[i + 1][0], body_fg[i + 1][1], fill="#c01c28", width=2)

    # Рисуем точки на графике
    for x, y in body_m:
        platno.create_oval(x - 2.5, y - 2.5, x + 2.5, y + 2.5, fill="#1a5fb4", outline="")
    for x, y in body_fg:
        platno.create_oval(x - 2.5, y - 2.5, x + 2.5, y + 2.5, fill="#c01c28", outline="")

    # Легенда графика
    platno.create_rectangle(okraj_lavy + 12, okraj_horny + 6, okraj_lavy + 24, okraj_horny + 18, fill="#1a5fb4", outline="")
    platno.create_text(okraj_lavy + 30, okraj_horny + 12, text="Pôvodné: hmotnosť m [kg]", anchor="w", font=("Arial", 8, "bold"))

    platno.create_rectangle(okraj_lavy + 195, okraj_horny + 6, okraj_lavy + 207, okraj_horny + 18, fill="#c01c28", outline="")
    platno.create_text(okraj_lavy + 213, okraj_horny + 12, text="Vypočítané: gravitačná sila Fg [N]", anchor="w", font=("Arial", 8, "bold"))


def generovat_a_spracovat():
    global vstupne_hodnoty, vypocitane_hodnoty

    # 1. Генерируем массив из 50 случайных значений массы m [kg]
    vstupne_hodnoty = []
    for i in range(50):
        nahodne_cislo = round(random.uniform(10, 100), 2)
        vstupne_hodnoty.append(nahodne_cislo)

    # 2. Работа с массивом (сортировка, min, max, среднее)
    zoradene_hodnoty = sorted(vstupne_hodnoty)
    min_hodnota = min(vstupne_hodnoty)
    max_hodnota = max(vstupne_hodnoty)
    priemer = round(sum(vstupne_hodnoty) / len(vstupne_hodnoty), 2)

    # 3. Вычисление силы притяжения Fg = m * g для всех 50 значений
    vypocitane_hodnoty = []
    for m in vstupne_hodnoty:
        grav_sila = round(m * GRAVITACNE_G, 2)
        vypocitane_hodnoty.append(grav_sila)

    # Обновляем текстовое поле (height=15)
    pole_hodnot.delete("1.0", tk.END)
    pole_hodnot.insert(tk.END, "1) Pôvodné pole hmotnosti m [kg] (50 ks):\n")
    pole_hodnot.insert(tk.END, ", ".join(str(x) for x in vstupne_hodnoty) + "\n\n")

    pole_hodnot.insert(tk.END, "2) Zoradené pole hmotnosti m [kg]:\n")
    pole_hodnot.insert(tk.END, ", ".join(str(x) for x in zoradene_hodnoty) + "\n\n")

    pole_hodnot.insert(tk.END, f"3) Gravitačná sila (sila príťažlivosti) Fg = m * {GRAVITACNE_G} [N]:\n")
    pole_hodnot.insert(tk.END, ", ".join(str(x) for x in vypocitane_hodnoty))

    # Обновляем статистику
    vysledok_statistika = (
        f"Min m: {min_hodnota} kg   |   "
        f"Max m: {max_hodnota} kg   |   "
        f"Priemer m: {priemer} kg"
    )
    label_statistika.config(text=vysledok_statistika)

    # 4. Перерисовываем график
    vykreslit_graf()


def vypocitat_vlastne_cislo():
    # Расчёт силы притяжения Fg = m * g для произвольного числа из поля ввода
    text_vstupu = vstup_m.get().replace(",", ".").strip()
    try:
        m_vlastne = float(text_vstupu)
        if m_vlastne <= 0:
            label_vlastny_vysledok.config(
                text="Chyba: Zadajte kladné číslo väčšie ako 0!",
                fg="#c01c28"
            )
            return
        fg_vlastne = round(m_vlastne * GRAVITACNE_G, 2)
        label_vlastny_vysledok.config(
            text=f"Gravitačná sila: Fg = {m_vlastne} * {GRAVITACNE_G} = {fg_vlastne} N",
            fg="#1e7e34"
        )
    except ValueError:
        label_vlastny_vysledok.config(
            text="Chyba: Zadajte platné číslo!",
            fg="#c01c28"
        )


# Создаём главное окно приложения
okno = tk.Tk()
okno.title("Zadanie - Výpočet gravitačnej sily Fg = m * g")
okno.geometry("1160x580")

# Левая панель: списки, статистика, кнопки и ручной ввод
lavy_panel = tk.Frame(okno)
lavy_panel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=15, pady=10)

nadpis = tk.Label(
    lavy_panel,
    text=f"Hmotnosť m [kg] a výpočet gravitačnej sily Fg = m * {GRAVITACNE_G} [N]:",
    font=("Arial", 11, "bold")
)
nadpis.pack(pady=5)

pole_hodnot = tk.Text(lavy_panel, height=15, width=65, font=("Consolas", 10))
pole_hodnot.pack(pady=5)

label_statistika = tk.Label(
    lavy_panel,
    text="",
    font=("Arial", 10, "bold"),
    fg="#1a5fb4"
)
label_statistika.pack(pady=8)

tlacidlo_generovat = tk.Button(
    lavy_panel,
    text="Vygenerovať nové hodnoty a prepočítať",
    font=("Arial", 10, "bold"),
    command=generovat_a_spracovat
)
tlacidlo_generovat.pack(pady=5)

oddelovac = tk.Frame(lavy_panel, height=2, bd=1, relief=tk.SUNKEN)
oddelovac.pack(fill=tk.X, padx=10, pady=12)

nadpis_vlastny = tk.Label(
    lavy_panel,
    text="Výpočet gravitačnej sily (sily príťažlivosti) Fg = m * g pre ľubovoľné číslo:",
    font=("Arial", 10, "bold")
)
nadpis_vlastny.pack()

ramcek_vstup = tk.Frame(lavy_panel)
ramcek_vstup.pack(pady=6)

label_m = tk.Label(ramcek_vstup, text="Zadajte hmotnosť m [kg]:", font=("Arial", 10))
label_m.pack(side=tk.LEFT, padx=5)

vstup_m = tk.Entry(ramcek_vstup, width=15, font=("Arial", 10))
vstup_m.pack(side=tk.LEFT, padx=5)

tlacidlo_vypocitat = tk.Button(
    ramcek_vstup,
    text="Vypočítať Fg",
    font=("Arial", 10, "bold"),
    command=vypocitat_vlastne_cislo
)
tlacidlo_vypocitat.pack(side=tk.LEFT, padx=5)

label_vlastny_vysledok = tk.Label(
    lavy_panel,
    text="Gravitačná sila: ---",
    font=("Arial", 10, "bold")
)
label_vlastny_vysledok.pack(pady=5)

# Правая панель: график сравнения
pravy_panel = tk.Frame(okno)
pravy_panel.pack(side=tk.RIGHT, fill=tk.BOTH, padx=15, pady=15)

platno = tk.Canvas(pravy_panel, width=520, height=420, bg="white", bd=1, relief=tk.SOLID)
platno.pack(pady=20)

# Запускаем генерацию и отрисовку при старте
generovat_a_spracovat()

okno.mainloop()