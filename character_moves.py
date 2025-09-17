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
        if (x == 790 and y < 560):
            y += 2
        elif (y == 560 and x > 0):
            x -= 2
        elif (y > 90 and x == 0):
            y -= 2
        elif (y == 90 and x < 790):
            x += 2
        if(x == 400 and y == 90):
            Shape = 'Triangle'
        delay(0.01)
    elif(Shape == 'Triangle'):
        if(x < 700 and y == 90):
            x += 2
        elif(x > 400 and y < 540):
            y+=3; x-=2
        elif(x > 100 and y > 90):
            y-=3; x-=2
        if (x == 400 and y == 90):
            Shape = 'Circle'
        delay(0.01)
    elif (Shape == 'Circle'):
        angle -= 0.01
        x = 400 + r * math.cos(angle)
        y = 300 + r * math.sin(angle)
        if (angle <= -1.5):
            Shape = 'Rectangle'
            x = 400
            y = 90
            angle = 4.17
        delay(0.01)
    char.draw_now(x, y)
    grass.draw_now(400, 30)

close_canvas()