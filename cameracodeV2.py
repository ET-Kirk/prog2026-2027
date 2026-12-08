import tkinter
import os
import time
import subprocess
from picamzero import Camera
 
# Thuismap ophalen
hom_dir = os.environ["HOME"]
 
# Camera initialiseren
cam = Camera()
 
 
def maak_en_sla_op_foto(afval_type):
 
    # Juiste map kiezen
    if afval_type == "papier":
        map_naam = "papier"
    elif afval_type == "restafval":
        map_naam = "restafval"
    elif afval_type == "GFT":
        map_naam = "GFT"
    else:
        map_naam = "onbekend"
 
    # Map aanmaken op Desktop
    map_path = f"{hom_dir}/Desktop/{map_naam}"
 
    if not os.path.exists(map_path):
        os.makedirs(map_path)
        print(f"Map '{map_naam}' aangemaakt op Desktop!")
 
    # Bestandsnaam maken
    huidige_tijd = time.strftime("%Y-%m-%d_%H-%M-%S")
    bestandsnaam = f"{map_path}/foto_{huidige_tijd}.jpg"
 
    try:
        print(f"Foto maken voor {afval_type}...")
 
        # Foto nemen
        cam.take_photo(bestandsnaam)
 
        # Foto openen
        proces = subprocess.Popen(["xdg-open", bestandsnaam])
 
        time.sleep(5)
        proces.terminate()
 
        print(f"Foto succesvol opgeslagen: {bestandsnaam}")
 
    except Exception as e:
        print(f"Er ging iets mis met de camera: {e}")
 
 
 
window = tkinter.Tk()
window.title("Afval sorteren")
 
# Venstergrootte instellen
venster_breedte = 650
venster_hoogte = 300
 
# Schermgrootte ophalen
scherm_breedte = window.winfo_screenwidth()
scherm_hoogte = window.winfo_screenheight()
 
# Venster in het midden van het scherm zetten
x = (scherm_breedte - venster_breedte) // 2
y = (scherm_hoogte - venster_hoogte) // 2
 
window.geometry(
    f"{venster_breedte}x{venster_hoogte}+{x}+{y}"
)
 
# Achtergrondkleur
window.configure(bg="lightgray")
 
# Titel boven de knoppen
titel = tkinter.Label(
    window,
    text="Kies het soort afval",
    font=("Arial", 20, "bold"),
    bg="lightgray"
)
titel.pack(pady=25)
 
# Frame voor de knoppen
top_frame = tkinter.Frame(window, bg="lightgray")
 
# Frame in het midden plaatsen
top_frame.place(relx=0.5, rely=0.6, anchor="center")
 
# Knop papier
btn1 = tkinter.Button(
    top_frame,
    text="PAPIER",
    width=15,
    height=3,
    font=("Arial", 12),
    command=lambda: maak_en_sla_op_foto("papier")
)
btn1.pack(side="left", padx=8)
 
# Knop restafval
btn2 = tkinter.Button(
    top_frame,
    text="RESTAFVAL",
    width=15,
    height=3,
    font=("Arial", 12),
    command=lambda: maak_en_sla_op_foto("restafval")
)
btn2.pack(side="left", padx=8)
 
# Knop GFT
btn3 = tkinter.Button(
    top_frame,
    text="GFT",
    width=15,
    height=3,
    font=("Arial", 12),
    command=lambda: maak_en_sla_op_foto("GFT")
)
btn3.pack(side="left", padx=8)
 
 
# Programma starten
window.mainloop()
 
