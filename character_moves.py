from pico2d import *
import math

open_canvas()

# fill here
char = load_image('character.png')
grass = load_image('grass.png')

x = 400
y = 90
r = 210
angle =  4.67
Shape = 'Rectangle'

while True:
    clear_canvas()
    if(Shape == 'Rectangle'):
        delay(0.01)
    elif(Shape == 'Circle'):
        delay(0.01)
    char.draw_now(x, y)
    grass.draw_now(400, 30)

close_canvas()