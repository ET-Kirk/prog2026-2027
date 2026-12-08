import tkinter
import os
import time as time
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
   
    map_path = f"{hom_dir}/Desktop/{map_naam}"
    if not os.path.exists(map_path):
        os.makedirs(map_path)
        print(f"Map '{map_naam}' aangemaakt op Desktop!")
 
    huidige_tijd = time.ctime()
    bestandsnaam = f"{map_path}/new_image_{huidige_tijd}.jpg"
   
    try:
        print(f"Foto maken voor {afval_type}...")
        cam.take_photo(bestandsnaam)
 
        proces = subprocess.Popen(["xdg-open", bestandsnaam])
        time.sleep(5)
        proces.terminate()
        print(f"Foto succesvol opgeslagen en getoond: {bestandsnaam}")
       
    except Exception as e:
        print(f"Er ging iets mis met de camera: {e}")
 
 
window = tkinter.Tk()
window.title("afval")
 
top_frame = tkinter.Frame(window)
top_frame.pack(pady=10)
 
 
btn1 = tkinter.Button(top_frame, text="papier",width=15,height=3, command=lambda: maak_en_sla_op_foto("papier"))
btn1.pack(side="left", padx=5)
 
btn2 = tkinter.Button(top_frame, text="restafval",width=15,height=3, command=lambda: maak_en_sla_op_foto("restafval"))
btn2.pack(side="left", padx=5)
 
btn3 = tkinter.Button(top_frame, text="GFT",width=15,height=3, command=lambda: maak_en_sla_op_foto("GFT"))
btn3.pack(side="left", padx=5)
 
window.mainloop()
