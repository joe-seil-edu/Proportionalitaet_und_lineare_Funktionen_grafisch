import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
import random
import string
import math

# -----------------
# Styles für Boxen
# -----------------
st.markdown("""
<style>
.stAlert {
  background-color: #2e6e2f !important;
  border: 1px solid #255824 !important;
  border-radius: 10px !important;
}
.stAlert p, .stAlert div, .stAlert span, .stAlert li, .stAlert code {
  color: #ffffff !important;
}
</style>
""", unsafe_allow_html=True)

# -----------------
# Hilfsfunktionen
# -----------------
def random_axis_labels():
    letters = list(string.ascii_letters)
    xlab = random.choice(letters)
    letters.remove(xlab)
    ylab = random.choice(letters)
    return xlab, ylab

def generate_task():
    # -----------------
    # Achsenbereich festlegen
    # -----------------
    valid_ranges = [0.5, 1, 2, 4, 5, 10, 20, 40, 50, 100, 200, 300, 400, 500]
    while True:
        x_range = random.choice(valid_ranges)
        y_range = random.choice(valid_ranges)
        if 0.1 <= x_range / y_range <= 10:
            break

    if random.choice([True, False]):  # positiver Quadrant
        x_min, x_max = 0, x_range
        y_min, y_max = 0, y_range
        quadrant = "positive"
    else:
        x_min, x_max = -x_range, x_range
        y_min, y_max = -y_range, y_range
        quadrant = "full"

    x = np.linspace(x_min, x_max, 400)
    xlab, ylab = random_axis_labels()
    task_type = random.choice(["proportional", "linear", "nonlinear"])

    # -----------------
    # Gitterdefinition
    # -----------------
    major_xticks = np.linspace(x_min, x_max, 5)
    major_yticks = np.linspace(y_min, y_max, 5)
    minor_xticks = np.linspace(x_min, x_max, 21)
    minor_yticks = np.linspace(y_min, y_max, 21)

    # -----------------
    # Aufgabe erzeugen
    # -----------------
    points_to_plot = []  # für Marker
    solution_followup = None

    if task_type == "proportional":
        x2_candidates = [val for val in minor_xticks if val != 0 and val >= x_max / 3]
        x2 = random.choice(x2_candidates)
        y2 = random.choice(minor_yticks)
        k = y2 / x2
        y = k * x
        solution_main = (
            f"({ylab} ist eine lineare Funktion von {xlab}, weil die Kurve eine Gerade ist.)\n\n"
            f"{ylab} ist proportional zu {xlab}, weil die Kurve eine Ursprungsgerade ist."
        )
        followup_q = f"Bestimme die Proportionalitätskonstante k und schreibe dann die Gleichung von {ylab} in Abhängigkeit von {xlab}."
        points_to_plot = [(0,0), (x2, y2)]
        solution_followup = (
            f"Die Proportionalitätskonstante $k$ wird mit $\\frac{{\\Delta {ylab}}}{{\\Delta {xlab}}}$ berechnet. "
            "Dazu kannst du zum Beispiel die rot eingezeichneten Punkte wählen.\n\n"
            f"$k = \\dfrac{{\\Delta {ylab}}}{{\\Delta {xlab}}} = \\dfrac{{{round(y2,2)} - 0}}{{{round(x2,2)} - 0}} = {round(k,2)}$\n\n"
            f"Die Gleichung lautet also:\n\n"
            f"${ylab}={round(k,2)}\\cdot {xlab}$" 
        )
        if math.isclose(k, 0.0, abs_tol=1e-5):
            solution_main += f"\n\nIn diesem speziellen Fall würde man aber eher sagen, dass {ylab} für alle Werte von {xlab} konstant ($=0$) bleibt, da die Gerade horizontal ist."
            solution_followup += f"\n $=0$"


    elif task_type == "linear":
        y1_candidates = [val for val in minor_yticks if val != 0]
        y1 = random.choice(y1_candidates)
        x1 = 0

        if quadrant == "positive":
            x2_candidates = [val for val in minor_xticks if val >= x_max / 3]
        else:
            range_third = (x_max - x_min) / 3
            x2_candidates = [val for val in minor_xticks if abs(val - x1) >= range_third]

        x2 = random.choice(x2_candidates)
        y2 = random.choice(minor_yticks)

        m = (y2 - y1) / (x2 - x1)
        p = y1 - m * x1
        y = m * x + p

        solution_main = (
            f"{ylab} ist eine lineare Funktion von {xlab}, weil die Kurve eine Gerade ist.\n\n"
            f"({ylab} ist nicht proportional zu {xlab}, weil die Gerade nicht durch den Ursprung verläuft.)"
        )
        followup_q = f"Bestimme die Steigung m und den {ylab}-Achsenabschnitt p! Schreibe dann die Gleichung von {ylab} in Abhängigkeit von {xlab}."
        points_to_plot = [(x1, y1), (x2, y2)]
        y1_val = round(y1, 2)
        y1_str = f"({y1_val})" if y1_val < 0 else f"{y1_val}"
        solution_followup = (
            f"Den {ylab}-Achsenabschnitt $p$ kannst du direkt ablesen:\n\n"
            f"$p = {round(p,2)}$\n\n"
            f"Die Steigung $m$ wird mit $\\frac{{\\Delta {ylab}}}{{\\Delta {xlab}}}$ berechnet. "
            "Dazu kannst du zum Beispiel die rot eingezeichneten Punkte wählen.\n\n"
            f"$m = \\dfrac{{\\Delta {ylab}}}{{\\Delta {xlab}}} = \\dfrac{{{round(y2,2)} - {y1_str}}}{{{round(x2,2)} - {round(x1,2)}}} = {round(m,2)}$\n\n"
            f"Die Gleichung lautet also:\n\n"
            f"${ylab}={round(m,2)}\\cdot {xlab}+{round(p,2)}$"
        )
        if math.isclose(m, 0.0, abs_tol=1e-5):
            solution_main += f"\n\nIn diesem speziellen Fall würde man aber eher sagen, dass {ylab} für alle Werte von {xlab} konstant ($={round(p,2)}$) bleibt, da die Gerade horizontal ist."
            solution_followup += f"\n $={round(p,2)}$"

    else:  # nonlinear
        if random.choice([True, False]):  # Potenzfunktion
            # Punkt wählen
            xp = random.uniform(x_max/4, x_max)

            if quadrant == "positive":
                yp = random.uniform(y_max/4, y_max)
            else:
                if random.choice([True, False]):  # oberes oder unteres Vorzeichen
                    yp = random.uniform(y_max/4, y_max)
                else:
                    yp = random.uniform(-y_max, -y_max/4)

            # Exponent berechnen
            exp = np.log(abs(yp)) / np.log(abs(xp))

            # Funktion
            y = np.sign(yp) * (abs(x)**exp)

            solution_main = f"Diese Kurve stellt weder eine lineare Funktion noch eine Proportionalität dar, weil sie keine Gerade ist."
            followup_q = None

        else:  # trigonometrische Funktion
            while True:
                func = random.choice([np.sin, np.cos])
                # Frequenz so, dass Periode <= xmax/2
                freq = random.uniform(2*np.pi/(x_max/2), 4*np.pi/x_max)  
                shift = random.choice([y_range/2, -y_range/2, y_range/3, -y_range/3])
                y = func(freq * x) * (y_range/3) + shift

                # Sichtbarkeitsprüfung
                if np.min(y) < y_max and np.max(y) > y_min:
                    break

            solution_main = f"Diese Kurve stellt weder eine lineare Funktion noch eine Proportionalität dar, weil sie keine Gerade ist."
            followup_q = None

    from matplotlib.patches import FancyArrowPatch

    # -----------------
    # Plot erzeugen (ohne Marker!)
    # -----------------
    fig, ax = plt.subplots()

    # Spines auf Ursprung
    ax.spines['left'].set_position(('data', 0))
    ax.spines['bottom'].set_position(('data', 0))
    ax.spines['right'].set_color('none')
    ax.spines['top'].set_color('none')

    # Achsenlinien
    ax.axhline(0, color="black", linewidth=1.2, zorder=1)
    ax.axvline(0, color="black", linewidth=1.2, zorder=1)

    # Plot
    ax.plot(x, y, label="Funktion", color="blue", linewidth=2, zorder=2)


    # Achsentitel **als freien Text** platzieren
    ax.set_xlabel(xlab)
    ax.set_ylabel(ylab)
    ax.xaxis.label.set_visible(False)
    ax.yaxis.label.set_visible(False)

    ax.text(1.06 * x_max, 0.03*(y_max - y_min), xlab,
            ha='right', va='top', fontsize=12)
    ax.text(-0.01*(x_max - x_min), 1.04 * y_max, ylab,
            ha='left', va='bottom', rotation=0, fontsize=12)

    # --- Ticks & Gitter ---
    ax.set_xlim(x_min, x_max)
    ax.set_ylim(y_min, y_max)
    ax.set_xticks(major_xticks)
    ax.set_yticks(major_yticks)
    ax.set_xticks(minor_xticks, minor=True)
    ax.set_yticks(minor_yticks, minor=True)
    ax.grid(which='major', linestyle='--', color='gray', alpha=0.7, zorder=0)
    ax.grid(which='minor', linestyle=':', alpha=0.5, zorder=0)

    return {
        "fig": fig,
        "type": task_type,
        "solution_main": solution_main,
        "solution_followup": solution_followup,
        "followup_q": followup_q,
        "show_solution": False,
        "show_followup": False,
        "points_to_plot": points_to_plot,
    }

# -----------------
# Session-State initialisieren
# -----------------
if "tasks" not in st.session_state:
    st.session_state.tasks = [generate_task()]
    st.session_state.current_index = 0

# -----------------
# Hilfsfunktionen für Buttons
# -----------------
def show_main_solution():
    st.session_state.tasks[st.session_state.current_index]["show_solution"] = True

def show_followup_solution():
    st.session_state.tasks[st.session_state.current_index]["show_followup"] = True

def next_task():
    idx = st.session_state.current_index + 1
    if idx >= len(st.session_state.tasks):
        st.session_state.tasks.append(generate_task())
    st.session_state.current_index = idx

def prev_task():
    if st.session_state.current_index > 0:
        st.session_state.current_index -= 1

# -----------------
# Aktuelle Aufgabe
# -----------------
task = st.session_state.tasks[st.session_state.current_index]

fig = task["fig"]

# Falls Zusatzlösung eingeblendet: Marker & Linien nachträglich hinzufügen
if task["show_followup"] and task.get("points_to_plot"):
    ax = fig.axes[0]
    (x1, y1), (x2, y2) = task["points_to_plot"]

    # Achsenlabels aus dem Plot holen
    xlab = ax.get_xlabel()
    ylab = ax.get_ylabel()

    # Punkte
    ax.plot(x1, y1, "ro", zorder=3)
    ax.plot(x2, y2, "ro", zorder=3)

    # Für lineare Funktionen: Beschriftung "p" am ersten Punkt
    if task.get("type") == "linear":
        ax.annotate(
            "p",
            xy=(x1, y1),            # data coords: (0, p)
            xycoords="data",
            xytext=(-8, 0),         # shift a bit left of the axis
            textcoords="offset points",
            color="red",
            ha="right",
            va="center",
            zorder=4
        )

    # Delta-Linien
    ax.plot([x1, x2], [y1, y1], "r--", zorder=3)
    ax.plot([x2, x2], [y1, y2], "r--", zorder=3)

    # Beschriftungen
    ax.text((x1+x2)/2, y1, f"Δ{xlab}", color="red", ha="center", va="bottom", zorder=3)
    ax.text(x2, (y1+y2)/2, f"Δ{ylab}", color="red", ha="left", va="center", zorder=3)

st.pyplot(fig)
st.write("**Stellt diese Kurve eine lineare Funktion, eine Proportionalität oder keinen dieser beiden Zusammenhänge dar? Begründe deine Antwort!**")

# Hauptlösung
if not task["show_solution"]:
    st.button("Lösung einblenden", key=f"main_solution_{st.session_state.current_index}", on_click=show_main_solution)
else:
    # Dunkelgrüne Box für Hauptlösung
    st.success(task["solution_main"])

    # Zusatzfrage
    if task["followup_q"]:
        st.write("**" + task["followup_q"] + "**")
        if not task["show_followup"]:
            st.button("Lösung einblenden", key=f"followup_solution_{st.session_state.current_index}", on_click=show_followup_solution)
        else:
            # Dunkelgrüne Box für Zusatzlösung
            st.success(task["solution_followup"])

# Navigation
col1, col2 = st.columns([3, 1])  # linke Spalte breit, rechte schmal

with col1:
    if st.session_state.current_index > 0:
        st.button("⬅ Vorheriges Beispiel", on_click=prev_task)

with col2:
    if task["show_solution"] and (task["followup_q"] is None or task["show_followup"]):
        st.button("➡ Nächstes Beispiel", on_click=next_task)


