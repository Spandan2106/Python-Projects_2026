import turtle
import math
import random
import time
import tkinter

# Screen setup
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Space Invaders Pro")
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

# Game state variables
score = 0
high_score = 0
lives = 3
level = 1
game_started = False
game_over = False
paused = False
powerup_timer = 0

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
msg_pen.color("yellow")
msg_pen.penup()
msg_pen.hideturtle()

def show_start_screen():
    msg_pen.clear()
    
    # Title
    msg_pen.color("cyan")
    msg_pen.setposition(0, 175)
    msg_pen.write("SPACE INVADERS PRO", align="center", font=("Arial", 24, "bold"))

    # Controls Section
    msg_pen.color("yellow")
    msg_pen.setposition(0, 115)
    msg_pen.write("--- CONTROLS ---", align="center", font=("Arial", 15, "bold"))

    msg_pen.color("white")
    controls = [
        "Move Left / Right :  Left / Right Arrow Keys",
        "Fire Laser        :  Spacebar",
        "Pause / Resume    :  P Key",
        "Restart Game      :  R Key (on Game Over)"
    ]
    for i, line in enumerate(controls):
        msg_pen.setposition(0, 80 - (i * 26))
        msg_pen.write(line, align="center", font=("Arial", 12, "normal"))

    # Rules Section
    msg_pen.color("yellow")
    msg_pen.setposition(0, -45)
    msg_pen.write("--- HOW TO PLAY ---", align="center", font=("Arial", 15, "bold"))

    msg_pen.color("white")
    rules = [
        "• Destroy all alien waves before they reach the bottom.",
        "• Dodge orange enemy lasers (you have 3 lives).",
        "• Catch green drops for 7s of Triple-Shot power!"
    ]
    for i, line in enumerate(rules):
        msg_pen.setposition(0, -80 - (i * 26))
        msg_pen.write(line, align="center", font=("Arial", 12, "normal"))

    # Start Prompt
    msg_pen.color("lime")
    msg_pen.setposition(0, -195)
    msg_pen.write("Press SPACE or ENTER to Start", align="center", font=("Arial", 16, "bold"))

# Player setup
player = turtle.Turtle()
player.color("cyan")
player.shape("triangle")
player.penup()
player.speed(0)
player.setposition(0, -245)
player.setheading(90)
player.hideturtle()
player_speed = 22

# Player bullets pool
bullets = []
for _ in range(6):
    b = turtle.Turtle()
    b.color("yellow")
    b.shape("square")
    b.penup()
    b.speed(0)
    b.setheading(90)
    b.shapesize(0.2, 0.8)
    b.hideturtle()
    bullets.append(b)

bullet_speed = 18
last_shot_time = 0

# Enemy bullets pool
enemy_bullets = []
for _ in range(4):
    eb = turtle.Turtle()
    eb.color("orange")
    eb.shape("square")
    eb.penup()
    eb.speed(0)
    eb.setheading(270)
    eb.shapesize(0.2, 0.7)
    eb.hideturtle()
    enemy_bullets.append(eb)

enemy_bullet_speed = 8

# Power-up item
powerup = turtle.Turtle()
powerup.color("lime")
powerup.shape("turtle")
powerup.penup()
powerup.speed(0)
powerup.hideturtle()
powerup_active = False

# Enemies setup
enemies = []
enemy_speed = 2.5

def spawn_wave(wave_level):
    for e in enemies:
        e.hideturtle()
    enemies.clear()

    rows = min(2 + (wave_level // 2), 4)
    cols = 6
    colors = ["red", "magenta", "orange", "pink"]

    for r in range(rows):
        for c in range(cols):
            enemy = turtle.Turtle()
            enemy.color(colors[r % len(colors)])
            enemy.shape("circle")
            enemy.penup()
            enemy.speed(0)
            x = -200 + (c * 80)
            y = 230 - (r * 45)
            enemy.setposition(x, y)
            enemies.append(enemy)

# Movement and action controls
def start_game():
    global game_started, last_shot_time
    if not game_started:
        game_started = True
        last_shot_time = time.time()  # Prevent instant shot when pressing Space to start
        msg_pen.clear()
        player.showturtle()
        spawn_wave(level)
        update_hud()

def handle_space():
    if not game_started:
        start_game()
    else:
        fire_bullet()

def move_left():
    if game_started and not paused and not game_over:
        x = max(-260, player.xcor() - player_speed)
        player.setx(x)

def move_right():
    if game_started and not paused and not game_over:
        x = min(260, player.xcor() + player_speed)
        player.setx(x)

def fire_bullet():
    global last_shot_time
    if not game_started or paused or game_over:
        return

    now = time.time()
    cooldown = 0.18 if powerup_timer > 0 else 0.35
    if now - last_shot_time < cooldown:
        return
    last_shot_time = now

    if powerup_timer > 0:
        offsets = [-15, 0, 15]
        fired = 0
        for b in bullets:
            if not b.isvisible() and fired < 3:
                b.color("lime")
                b.setposition(player.xcor() + offsets[fired], player.ycor() + 15)
                b.showturtle()
                fired += 1
    else:
        for b in bullets:
            if not b.isvisible():
                b.color("yellow")
                b.setposition(player.xcor(), player.ycor() + 15)
                b.showturtle()
                break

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
    global score, lives, level, game_over, paused, enemy_speed, powerup_timer, powerup_active
    if not game_started or not game_over:
        return
    score = 0
    lives = 3
    level = 1
    enemy_speed = 2.5
    powerup_timer = 0
    powerup_active = False
    game_over = False
    paused = False

    msg_pen.clear()
    powerup.hideturtle()
    for b in bullets:
        b.hideturtle()
    for eb in enemy_bullets:
        eb.hideturtle()

    player.color("cyan")
    player.setposition(0, -245)
    player.showturtle()
    spawn_wave(level)
    update_hud()

def is_collision(t1, t2, threshold=22):
    return math.hypot(t1.xcor() - t2.xcor(), t1.ycor() - t2.ycor()) < threshold

# Keyboard bindings
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(handle_space, "space")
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

while True:
    frame_start = time.time()
    screen.update()

    if game_started and not paused and not game_over:
        # Handle active power-up countdown
        if powerup_timer > 0:
            powerup_timer -= FRAME_TIME
            if powerup_timer <= 0:
                player.color("cyan")

        # Move enemies and check wall hit once per frame
        hit_wall = False
        for enemy in enemies:
            enemy.setx(enemy.xcor() + enemy_speed)
            if enemy.xcor() > 260 or enemy.xcor() < -260:
                hit_wall = True

        if hit_wall:
            enemy_speed *= -1
            for enemy in enemies:
                enemy.sety(enemy.ycor() - 22)

        # Random enemy shooting
        if enemies and random.random() < (0.02 + level * 0.005):
            shooter = random.choice(enemies)
            for eb in enemy_bullets:
                if not eb.isvisible():
                    eb.setposition(shooter.xcor(), shooter.ycor() - 15)
                    eb.showturtle()
                    break

        # Move player bullets
        for b in bullets:
            if b.isvisible():
                b.sety(b.ycor() + bullet_speed)
                if b.ycor() > 270:
                    b.hideturtle()
                    continue

                # Check hit on enemies
                for enemy in enemies[:]:
                    if is_collision(b, enemy):
                        b.hideturtle()
                        enemy.hideturtle()
                        enemies.remove(enemy)
                        score += 10 * level
                        if score > high_score:
                            high_score = score
                        update_hud()

                        # 20% chance to drop triple-shot power-up
                        if not powerup_active and random.random() < 0.20:
                            powerup_active = True
                            powerup.setposition(enemy.xcor(), enemy.ycor())
                            powerup.showturtle()
                        break

        # Move enemy bullets
        for eb in enemy_bullets:
            if eb.isvisible():
                eb.sety(eb.ycor() - enemy_bullet_speed)
                if eb.ycor() < -270:
                    eb.hideturtle()
                elif is_collision(eb, player, threshold=20):
                    eb.hideturtle()
                    lives -= 1
                    update_hud()
                    if lives <= 0:
                        game_over = True

        # Move power-up item
        if powerup_active:
            powerup.sety(powerup.ycor() - 4)
            if powerup.ycor() < -270:
                powerup.hideturtle()
                powerup_active = False
            elif is_collision(powerup, player, threshold=25):
                powerup.hideturtle()
                powerup_active = False
                powerup_timer = 7.0
                player.color("lime")

        # Check if enemies reached bottom or collided with player
        for enemy in enemies:
            if is_collision(player, enemy) or enemy.ycor() < -230:
                game_over = True
                break

        # Advance to next level when wave is cleared
        if not enemies and not game_over:
            level += 1
            enemy_speed = (2.5 + level * 0.4) * (1 if enemy_speed > 0 else -1)
            spawn_wave(level)
            update_hud()

        # Display Game Over screen
        if game_over:
            player.hideturtle()
            msg_pen.clear()
            msg_pen.color("red")
            msg_pen.setposition(0, 10)
            msg_pen.write("GAME OVER", align="center", font=("Arial", 26, "bold"))
            msg_pen.color("white")
            msg_pen.setposition(0, -25)
            msg_pen.write("Press 'R' to Restart", align="center", font=("Arial", 14, "normal"))

    # Cap frame rate
    elapsed = time.time() - frame_start
    if elapsed < FRAME_TIME:
        time.sleep(FRAME_TIME - elapsed)