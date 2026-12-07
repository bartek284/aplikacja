
import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import numpy as np
import random

# Ustawienia strony Streamlit
st.set_page_config(page_title="Mikołaj w Streamlit", layout="centered")
st.title("Interaktywny Święty Mikołaj 🎅")

# Panel boczny - Kontrolki
st.sidebar.header("Ustawienia wizualizacji")

# 1. Zmiana koloru skóry Mikołaja
kolor_skory = st.sidebar.color_picker("Wybierz kolor skóry Mikołaja", "#FFD0A0")

# 2. Zmiana liczby prezentów
liczba_prezentow = st.sidebar.slider("Liczba prezentów w saniach", min_value=0, max_value=5, value=2)

# 3. Zmiana czapki
typ_czapki = st.sidebar.selectbox(
    "Wybierz styl czapki Mikołaja",
    ["Tradycyjna Czerwona", "Elfia Zielona", "Zimowa Niebieska"]
)

# Mapowanie czapki na kolory
if typ_czapki == "Tradycyjna Czerwona":
    kolor_czapki = '#D71920'
    kolor_pompona = '#FFFFFF'
elif typ_czapki == "Elfia Zielona":
    kolor_czapki = '#145A32'
    kolor_pompona = '#FFD700'
else:
    kolor_czapki = '#1F77B4'
    kolor_pompona = '#FFFFFF'

# Rysowanie sceny
random.seed(10)

fig, ax = plt.subplots(figsize=(15, 8))
ax.set_xlim(0, 15)
ax.set_ylim(0, 9)
ax.set_aspect('equal')
ax.axis('off')

# KOLORY STAŁE
red = '#D71920'
white = '#FFFFFF'
brown = '#8B4513'
gold = '#FFD700'
green = '#145A32'

# TŁO - zimowa noc
ax.set_facecolor('#10294A')
fig.patch.set_facecolor('#10294A')

# Księżyc
ax.add_patch(patches.Circle(
    (12.5, 7.5), 0.65,
    color='#FFF4C2', zorder=1
))

# Gwiazdy
for i in range(60):
    x = random.uniform(0, 15)
    y = random.uniform(4.5, 8.8)
    ax.scatter(x, y, color='white',
               s=random.randint(5, 25),
               alpha=0.8, zorder=2)

# PŁATKI ŚNIEGU
for i in range(180):
    x = random.uniform(0, 15)
    y = random.uniform(0.5, 9)
    size = random.randint(8, 35)
    ax.scatter(x, y, color='white',
               s=size, alpha=random.uniform(0.4, 0.9),
               zorder=15)

# ZIEMIA - ŚNIEG
ax.add_patch(patches.Rectangle(
    (0, 0), 15, 0.8,
    color='#F0F8FF', zorder=2
))

# CHOINKI
def choinka(x, y, skala=1):
    ax.add_patch(patches.Rectangle(
        (x-0.12*skala, y), 0.24*skala,
        0.6*skala, color='#70452B', zorder=3
    )) 
    for poziom in range(3):
        szer = (0.9 - poziom*0.18)*skala
        wys = y + (0.35 + poziom*0.55)*skala
        ax.add_patch(patches.Polygon(
            [(x-szer, wys),
             (x+szer, wys),
             (x, wys+1.0*skala)],
            color='#145A32', zorder=3
        ))
        ax.scatter(
            x + random.uniform(-szer*0.7, szer*0.7),
            wys + 0.3*skala,
            color=gold, s=12, zorder=4
        )

for x in [0.8, 2.5, 13.5, 14.5]:
    choinka(x, 0.8, 0.8)

# RENIFER
def renifer(x, y, skala=1):
    ax.add_patch(patches.Ellipse(
        (x, y), 1.1*skala, 0.55*skala,
        color=brown, zorder=5
    ))
    ax.add_patch(patches.Polygon(
        [(x-0.4*skala, y+0.1*skala),
         (x-0.65*skala, y+0.45*skala),
         (x-0.45*skala, y+0.55*skala),
         (x-0.15*skala, y+0.15*skala)],
        color=brown, zorder=5
    ))
    ax.add_patch(patches.Circle(
        (x-0.65*skala, y+0.5*skala),
        0.23*skala, color=brown, zorder=6
    ))
    ax.add_patch(patches.Ellipse(
        (x-0.85*skala, y+0.4*skala),
        0.3*skala, 0.2*skala,
        color='#C68642', zorder=7
    ))
    ax.scatter(
        x-1.0*skala, y+0.43*skala,
        color=red, s=45*skala, zorder=8
    )
    ax.scatter(
        x-0.72*skala, y+0.58*skala,
        color='black', s=12*skala, zorder=8
    )
    ax.plot(
        [x-0.65*skala, x-0.55*skala, x-0.45*skala],
        [y+0.7*skala, y+1.0*skala, y+1.1*skala],
        color='#D2A679', linewidth=3*skala, zorder=7
    )
    ax.plot(
        [x-0.55*skala, x-0.85*skala],
        [y+0.95*skala, y+1.05*skala],
        color='#D2A679', linewidth=3*skala, zorder=7
    )
    for dx in [-0.3, 0.3]:
        ax.plot(
            [x+dx*skala, x+dx*skala],
            [y-0.15*skala, y-0.65*skala],
            color=brown, linewidth=3*skala, zorder=4
        )

renifer(2.0, 3.0, 0.8)
renifer(4.0, 3.0, 0.8)
renifer(6.0, 3.0, 0.8)

# Uprząż
ax.plot([1.2, 6.8], [2.8, 2.8],
        color=gold, linewidth=2, zorder=4)

# SANIE
ax.plot([7, 12.5], [1.2, 1.2],
        color=gold, linewidth=6,
        solid_capstyle='round', zorder=5)
ax.plot([7.3, 7], [1.2, 1.8],
        color=gold, linewidth=4, zorder=5)
ax.plot([12.1, 12.5], [1.2, 1.8],
        color=gold, linewidth=4, zorder=5)

ax.add_patch(patches.Rectangle(
    (7.3, 1.7), 4.5, 0.35,
    facecolor=red, edgecolor=gold,
    linewidth=3, zorder=5
))
ax.add_patch(patches.Rectangle(
    (8.1, 2.05), 2.8, 0.2,
    color='#8B0000', zorder=5
))

# MIKOŁAJ - CIAŁO i dynamiczna skóra
ax.add_patch(patches.Ellipse(
    (9.4, 3.1), 1.7, 1.5,
    color=red, zorder=6
))
ax.add_patch(patches.Rectangle(
    (8.75, 2.85), 1.3, 0.15,
    color=white, zorder=7
))

# Twarz (wykorzystuje pobrany kolor skóry)
ax.add_patch(patches.Circle(
    (9.4, 4.3), 0.55,
    facecolor=kolor_skory,
    edgecolor='black', zorder=7
))

ax.add_patch(patches.Polygon(
    [(8.95, 4.15), (9.85, 4.15),
     (9.65, 3.55), (9.4, 3.75),
     (9.15, 3.55)],
    color=white, zorder=8
))
ax.add_patch(patches.Ellipse(
    (9.2, 4.15), 0.4, 0.18,
    color=white, zorder=9
))
ax.add_patch(patches.Ellipse(
    (9.6, 4.15), 0.4, 0.18,
    color=white, zorder=9
))
ax.scatter([9.22, 9.58], [4.42, 4.42],
           color='black', s=18, zorder=10)
ax.scatter(9.4, 4.25, color='#E87855',
           s=45, zorder=10)

# DYNAMICZNA CZAPKA
ax.add_patch(patches.Polygon(
    [(8.9, 4.65), (9.9, 4.65),
     (9.65, 5.55)],
    color=kolor_czapki, zorder=9
))
ax.add_patch(patches.Rectangle(
    (8.88, 4.6), 1.03, 0.18,
    color=white, zorder=10
))
ax.add_patch(patches.Circle(
    (9.65, 5.55), 0.15,
    color=kolor_pompona, zorder=10
))

# Worek
ax.add_patch(patches.Ellipse(
    (11.2, 3.3), 1.5, 1.6,
    color='#8B0000', zorder=7
))
ax.add_patch(patches.Polygon(
    [(10.7, 4.0), (11.7, 4.0),
     (11.5, 4.35), (10.9, 4.35)],
    color='#A52A2A', zorder=8
))
ax.add_patch(patches.Circle(
    (11.2, 3.3), 0.15,
    color=gold, zorder=9
))

# DYNAMICZNA LICZBA PREZENTÓW
pul_miejsca_prezentow = [
    (8.0, '#228B22'),
    (10.7, '#FFD700'),
    (8.5, '#4169E1'),
    (10.2, '#FF1493'),
    (9.9, '#8A2BE2')
]

for i in range(min(liczba_prezentow, len(pul_miejsca_prezentow))):
    px, p_kolor = pul_miejsca_prezentow[i]
    ax.add_patch(patches.Rectangle(
        (px, 2.2), 0.55, 0.45,
        facecolor=p_kolor, edgecolor=white,
        linewidth=2, zorder=8
    ))
    ax.plot([px+0.27, px+0.27], [2.2, 2.65],
            color=red, linewidth=3, zorder=9)
    ax.plot([px, px+0.55], [2.42, 2.42],
            color=red, linewidth=3, zorder=9)

# Napisy
ax.text(
    7.5, 7.8,
    "WESOŁYCH ŚWIĄT!",
    fontsize=27, fontweight='bold',
    color='#FFD700', ha='center',
    zorder=20
)
ax.text(
    7.5, 7.25,
    "Święty Mikołaj w zimowej krainie",
    fontsize=14, color='white',
    ha='center', zorder=20
)

# Wyświetlanie w Streamlit
st.pyplot(fig)
