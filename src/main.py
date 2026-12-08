from ursina import *
from constants import *

app = Ursina()
window.borderless = True
window.fullscreen = True

mouse.visible = False
Entity(model="quad", scale=(16/9, 1), texture=TEXTURES["patient's bed"], parent=camera.ui)
Entity(model="quad", scale=(0.5,0.5), texture=TEXTURES["door"], parent=camera.ui,position=(0.5,-0.3))
Cursor( origin=(-0.5,0.5), scale=24/270, texture="../assets/textures/cursor.png")

def update():
    pass

app.run()
