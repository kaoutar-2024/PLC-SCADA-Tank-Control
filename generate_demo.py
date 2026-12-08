from PIL import Image, ImageDraw
from pathlib import Path
from controller import step
frames=[]
level,pump=20,False
for i in range(65):
    level,pump=step(level,pump,True,False,2)
    im=Image.new("RGB",(720,360),"#f1f5f9")
    d=ImageDraw.Draw(im)
    d.text((25,25),"VIRTUAL TANK | Python controller simulation",fill="#172554")
    d.rectangle((260,65,460,300),outline="#475569",width=4)
    d.rectangle((264,296-int(level*2.27),456,296),fill="#38bdf8")
    d.text((490,110),f"Level: {level:.0f}%",fill="#172554")
    d.text((490,150),"Pump: ON" if pump else "Pump: OFF",fill="#15803d" if pump else "#475569")
    d.text((25,330),"Generated from controller.py; not OpenPLC runtime.",fill="#475569")
    frames.append(im)
Path("results").mkdir(exist_ok=True)
frames[0].save("results/demo.gif",save_all=True,append_images=frames[1:],duration=180,loop=0)
