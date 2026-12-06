from ursina import *
from constants import *

app = Ursina()

Entity(model="quad", scale=(16/9, 1), texture=TEXTURES["patient"], parent=camera.ui)

app.run()
