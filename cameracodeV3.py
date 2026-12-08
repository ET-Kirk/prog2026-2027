 
import tkinter
import os
import time
import subprocess
from picamzero import Camera
 
hom_dir = os.environ["HOME"]
cam = Camera()
 
 
def maak_en_sla_op_foto(afval_type):
 
    if afval_type == "papier":
        map_naam = "papier"
 
    elif afval_type == "restafval":
        map_naam = "restafval"
 
    elif afval_type == "GFT":
        map_naam = "GFT"
 
    else:
        map_naam = "onbekend"
 
    # Map aanmaken op Desktop
    map_path = os.path.join(hom_dir, "Desktop", map_naam)
 
    if not os.path.exists(map_path):
        os.makedirs(map_path)
 
    # Bestandsnaam met datum en tijd
    huidige_tijd = time.strftime("%Y-%m-%d_%H-%M-%S")
    bestandsnaam = os.path.join(
        map_path,
        f"foto_{huidige_tijd}.jpg"
    )
 
    try:
        status_label.config(text="Foto wordt gemaakt...")
 
        window.update_idletasks()
 
        # Foto maken
        cam.take_photo(bestandsnaam)
 
        status_label.config(
            text=f"Foto opgeslagen bij {afval_type}!"
        )
 
        print(f"Foto opgeslagen: {bestandsnaam}")
 
        # Foto openen
        proces = subprocess.Popen(
            ["xdg-open", bestandsnaam]
        )
 
        # Foto 5 seconden tonen
        window.after(5000, proces.terminate)
 
    except Exception as e:
 
        status_label.config(
            text="Er ging iets mis met de camera!"
        )
 
        print(f"Camera fout: {e}")
 
 
window = tkinter.Tk()
 
window.title("Afval sorteren")
 
# Fullscreen inschakelen
window.attributes("-fullscreen", True)
 
# Achtergrondkleur
window.configure(bg="#eeeeee")
 
 
titel = tkinter.Label(
    window,
    text="AFVAL SORTEREN",
    font=("Arial", 32, "bold"),
    bg="#eeeeee",
    fg="#222222"
)
 
titel.place(
    relx=0.5,
    rely=0.30,
    anchor="center"
)
 
 
# Ondertitel
ondertitel = tkinter.Label(
    window,
    text="Kies het soort afval",
    font=("Arial", 20),
    bg="#eeeeee",
    fg="#444444"
)
 
ondertitel.place(
    relx=0.5,
    rely=0.40,
    anchor="center"
)
 
 
top_frame = tkinter.Frame(
    window,
    bg="#eeeeee"
)
 
top_frame.place(
    relx=0.5,
    rely=0.58,
    anchor="center"
)
 
 
btn1 = tkinter.Button(
    top_frame,
    text="PAPIER",
    width=15,
    height=4,
    font=("Arial", 18, "bold"),
    bg="#3498db",
    fg="white",
    activebackground="#2980b9",
    command=lambda: maak_en_sla_op_foto("papier")
)
 
btn1.pack(side="left", padx=12)
 
btn2 = tkinter.Button(
    top_frame,
    text="RESTAFVAL",
    width=15,
    height=4,
    font=("Arial", 18, "bold"),
    bg="#555555",
    fg="white",
    activebackground="#333333",
    command=lambda: maak_en_sla_op_foto("restafval")
)
 
btn2.pack(side="left", padx=12)
 
 
btn3 = tkinter.Button(
    top_frame,
    text="GFT",
    width=15,
    height=4,
    font=("Arial", 18, "bold"),
    bg="#27ae60",
    fg="white",
    activebackground="#219150",
    command=lambda: maak_en_sla_op_foto("GFT")
)
 
btn3.pack(side="left", padx=12)
 
 
 
status_label = tkinter.Label(
    window,
    text="Klaar om afval te sorteren!",
    font=("Arial", 18),
    bg="#eeeeee",
    fg="#222222"
)
 
status_label.place(
    relx=0.5,
    rely=0.78,
    anchor="center"
)
 
 
window.bind(
    "<Escape>",
    lambda event: window.destroy()
)
 
window.mainloop()
 
 
