from pico2d import *
import math

open_canvas()

# 완료
char = load_image('character.png')
grass = load_image('grass.png')

Shape = 'Rectangle'

# 사각형 꼭짓점 (반시계)
rect_points = [(400, 90), (800, 90), (800, 510), (0, 510), (0, 90), (400, 90)]
# 삼각형 꼭짓점 (반시계, 우하단 -> 우상단 -> 좌하단)
tri_points = [(400, 90), (800, 510), (0, 510), (400, 90)]
# 원 중심과 반지름 (시작점이 (400, 90)에서 시작)
circle_cx, circle_cy = 400, 345  # 중심은 (400, 90+255)
circle_radius = 255

while True:
    if Shape == 'Rectangle':
        for i in range(len(rect_points) - 1):
            sx, sy = rect_points[i]
            ex, ey = rect_points[i + 1]
            for t in range(0, 100, 2):
                x = sx + (ex - sx) * t / 100
                y = sy + (ey - sy) * t / 100
                clear_canvas()
                grass.draw(400, 30)
                char.draw(x, y)
                update_canvas()
                delay(0.01)
        Shape = 'Triangle'
    elif Shape == 'Triangle':
        for i in range(len(tri_points) - 1):
            sx, sy = tri_points[i]
            ex, ey = tri_points[i + 1]
            for t in range(0, 100, 2):
                x = sx + (ex - sx) * t / 100
                y = sy + (ey - sy) * t / 100
                clear_canvas()
                grass.draw(400, 30)
                char.draw(x, y)
                update_canvas()
                delay(0.01)
        Shape = 'Circle'
    elif Shape == 'Circle':
        # 원 운동 (시계방향), 시작점 (400, 90)
        for deg in range(270, -90, -2):  # 270도에서 시작해서 시계방향
            rad = math.radians(deg)
            x = circle_cx + circle_radius * math.cos(rad)
            y = circle_cy + circle_radius * math.sin(rad)
            clear_canvas()
            grass.draw(400, 30)
            char.draw(x, y)
            update_canvas()
            delay(0.01)
        Shape = 'Rectangle'

    # esc 키 누르면 종료
    events = get_events()
    for event in events:
        if event.type == SDL_KEYDOWN and event.key == SDLK_ESCAPE:
            close_canvas()
            exit()

close_canvas()