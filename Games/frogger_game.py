import turtle
import math
import random
import time
import tkinter

# Screen setup
screen = turtle.Screen()
screen.bgcolor("#111111")
screen.title("Frogger Pro")
screen.setup(width=600, height=650)
screen.tracer(0)

# Draw border
border_pen = turtle.Turtle()
border_pen.speed(0)
border_pen.color("white")
border_pen.penup()
border_pen.setposition(-280, -280)
border_pen.pendown()
border_pen.pensize(3)
for _ in range(4):
    border_pen.fd(560)
    border_pen.lt(90)
border_pen.hideturtle()

# Draw safe zones (Start & Goal)
zone_pen = turtle.Turtle()
zone_pen.speed(0)
zone_pen.penup()
zone_pen.hideturtle()

def draw_zones():
    zone_pen.clear()
    # Goal Zone (Top)
    zone_pen.color("#1b4d3e")
    zone_pen.setposition(-278, 220)
    zone_pen.begin_fill()
    for _ in range(2):
        zone_pen.fd(556)
        zone_pen.fd(0)
        zone_pen.lt(90)
        zone_pen.fd(58)
        zone_pen.lt(90)
    zone_pen.end_fill()

    # Start Zone (Bottom)
    zone_pen.color("#2c3e50")
    zone_pen.setposition(-278, -278)
    zone_pen.begin_fill()
    for _ in range(2):
        zone_pen.fd(556)
        zone_pen.lt(90)
        zone_pen.fd(58)
        zone_pen.lt(90)
    zone_pen.end_fill()

# Game state variables
score = 0
high_score = 0
lives = 3
level = 1
game_started = False
game_over = False
paused = False

# HUD Pen
hud_pen = turtle.Turtle()
hud_pen.speed(0)
hud_pen.color("white")
hud_pen.penup()
hud_pen.hideturtle()

def update_hud():
    hud_pen.clear()
    hud_pen.setposition(-270, 290)
    hud_pen.write(
        f"Score: {score}  |  High: {high_score}  |  Level: {level}  |  Lives: {'♥ ' * lives}",
        align="left",
        font=("Arial", 13, "bold"),
    )

# Status / Start Screen message pen
msg_pen = turtle.Turtle()
msg_pen.speed(0)
msg_pen.penup()
msg_pen.hideturtle()

def show_start_screen():
    msg_pen.clear()

    msg_pen.color("lime")
    msg_pen.setposition(0, 175)
    msg_pen.write("FROGGER PRO", align="center", font=("Arial", 24, "bold"))

    msg_pen.color("yellow")
    msg_pen.setposition(0, 115)
    msg_pen.write("--- CONTROLS ---", align="center", font=("Arial", 15, "bold"))

    msg_pen.color("white")
    controls = [
        "Move Frog        :  Arrow Keys (Up / Down / Left / Right)",
        "Start Game       :  Spacebar or Enter",
        "Pause / Resume   :  P Key",
        "Restart Game     :  R Key (on Game Over)",
    ]
    for i, line in enumerate(controls):
        msg_pen.setposition(0, 80 - (i * 26))
        msg_pen.write(line, align="center", font=("Arial", 12, "normal"))

    msg_pen.color("yellow")
    msg_pen.setposition(0, -45)
    msg_pen.write("--- HOW TO PLAY ---", align="center", font=("Arial", 15, "bold"))

    msg_pen.color("white")
    rules = [
        "• Cross the busy highway to reach the green Goal Zone.",
        "• Avoid fast cars and trucks (you have 3 lives).",
        "• Each crossing increases Level, traffic speed, and points!",
    ]
    for i, line in enumerate(rules):
        msg_pen.setposition(0, -80 - (i * 26))
        msg_pen.write(line, align="center", font=("Arial", 12, "normal"))

    msg_pen.color("cyan")
    msg_pen.setposition(0, -195)
    msg_pen.write("Press SPACE or ENTER to Start", align="center", font=("Arial", 16, "bold"))

# Player (Frog) setup
player = turtle.Turtle()
player.color("lime")
player.shape("turtle")
player.penup()
player.speed(0)
player.setheading(90)
player.hideturtle()
STEP = 35

def reset_player():
    player.setposition(0, -245)
    player.setheading(90)

# Cars setup
cars = []
LANE_Y = [-190, -140, -90, -40, 10, 60, 110, 160]
CAR_COLORS = ["red", "orange", "yellow", "cyan", "magenta", "deepskyblue"]

def spawn_traffic(current_level):
    for c in cars:
        c.hideturtle()
    cars.clear()

    base_speed = 2.2 + (current_level * 0.45)
    for idx, y in enumerate(LANE_Y):
        direction = 1 if idx % 2 == 0 else -1
        lane_speed = (base_speed + random.uniform(0.2, 1.4)) * direction
        cars_in_lane = 2 if current_level < 3 else 3

        for i in range(cars_in_lane):
            car = turtle.Turtle()
            car.shape("square")
            is_truck = (idx % 3 == 0 and i == 0)
            car.shapesize(stretch_wid=1.1, stretch_len=3.2 if is_truck else 2.0)
            car.color(random.choice(CAR_COLORS))
            car.penup()
            car.speed(0)

            spacing = 540 / cars_in_lane
            start_x = -250 + (i * spacing) + random.randint(-25, 25)
            car.setposition(start_x, y)
            car.dx = lane_speed
            car.half_w = 32 if is_truck else 20
            cars.append(car)

# Controls
def start_game():
    global game_started
    if not game_started:
        game_started = True
        msg_pen.clear()
        draw_zones()
        reset_player()
        player.showturtle()
        spawn_traffic(level)
        update_hud()

def move_up():
    if game_started and not paused and not game_over:
        player.setheading(90)
        player.sety(min(250, player.ycor() + STEP))

def move_down():
    if game_started and not paused and not game_over:
        player.setheading(270)
        player.sety(max(-245, player.ycor() - STEP))

def move_left():
    if game_started and not paused and not game_over:
        player.setheading(180)
        player.setx(max(-255, player.xcor() - STEP))

def move_right():
    if game_started and not paused and not game_over:
        player.setheading(0)
        player.setx(min(255, player.xcor() + STEP))

def toggle_pause():
    global paused
    if not game_started or game_over:
        return
    paused = not paused
    msg_pen.clear()
    if paused:
        msg_pen.color("yellow")
        msg_pen.setposition(0, 0)
        msg_pen.write("PAUSED (Press P to Resume)", align="center", font=("Arial", 18, "bold"))

def restart_game():
    global score, lives, level, game_over, paused
    if not game_started or not game_over:
        return
    score = 0
    lives = 3
    level = 1
    game_over = False
    paused = False

    msg_pen.clear()
    draw_zones()
    reset_player()
    player.showturtle()
    spawn_traffic(level)
    update_hud()

def check_car_collision(frog, car):
    return (
        abs(frog.xcor() - car.xcor()) < (car.half_w + 10)
        and abs(frog.ycor() - car.ycor()) < 18
    )

# Keyboard bindings
screen.listen()
screen.onkeypress(move_up, "Up")
screen.onkeypress(move_down, "Down")
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(start_game, "space")
screen.onkeypress(start_game, "Return")
screen.onkeypress(toggle_pause, "p")
screen.onkeypress(toggle_pause, "P")
screen.onkeypress(restart_game, "r")
screen.onkeypress(restart_game, "R")

# Show Start Screen initially
show_start_screen()

# Main 60 FPS game loop
FPS = 60
FRAME_TIME = 1.0 / FPS

try:
    while True:
        frame_start = time.time()
        screen.update()

        if game_started and not paused and not game_over:
            # Move cars and wrap around edges
            for car in cars:
                car.setx(car.xcor() + car.dx)
                if car.dx > 0 and car.xcor() > 300:
                    car.setx(-300)
                elif car.dx < 0 and car.xcor() < -300:
                    car.setx(300)

                # Check collision with frog
                if check_car_collision(player, car):
                    lives -= 1
                    update_hud()
                    reset_player()
                    if lives <= 0:
                        game_over = True
                        break

            # Check if frog reached top Goal Zone
            if not game_over and player.ycor() >= 225:
                score += 100 * level
                if score > high_score:
                    high_score = score
                level += 1
                reset_player()
                spawn_traffic(level)
                update_hud()

            # Game Over display
            if game_over:
                player.hideturtle()
                msg_pen.clear()
                msg_pen.color("red")
                msg_pen.setposition(0, 10)
                msg_pen.write("GAME OVER", align="center", font=("Arial", 26, "bold"))
                msg_pen.color("white")
                msg_pen.setposition(0, -25)
                msg_pen.write("Press 'R' to Restart", align="center", font=("Arial", 14, "normal"))

        elapsed = time.time() - frame_start
        if elapsed < FRAME_TIME:
            time.sleep(FRAME_TIME - elapsed)

except (turtle.Terminator, tkinter.TclError):
    pass