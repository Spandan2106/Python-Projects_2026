import turtle
import math
import random

# Set up the screen
screen = turtle.Screen()
screen.bgcolor("black")
screen.title("Space Invaders")
screen.setup(width=600, height=600)
screen.tracer(0)

# Draw border
border_pen = turtle.Turtle()
border_pen.speed(0)
border_pen.color("white")
border_pen.penup()
border_pen.setposition(-280, -280)
border_pen.pendown()
border_pen.pensize(3)
for side in range(4):
    border_pen.fd(560)
    border_pen.lt(90)
border_pen.hideturtle()

# Score
score = 0
score_pen = turtle.Turtle()
score_pen.speed(0)
score_pen.color("white")
score_pen.penup()
score_pen.setposition(-270, 250)
score_pen.write(f"Score: {score}", align="left", font=("Arial", 14, "normal"))
score_pen.hideturtle()

# Create the player
player = turtle.Turtle()
player.color("cyan")
player.shape("triangle")
player.penup()
player.speed(0)
player.setposition(0, -240)
player.setheading(90)
player_speed = 20

# Create the player's bullet
bullet = turtle.Turtle()
bullet.color("yellow")
bullet.shape("square")
bullet.penup()
bullet.speed(0)
bullet.setheading(90)
bullet.shapesize(0.2, 0.8)
bullet.hideturtle()
bullet_speed = 15
bullet_state = "ready"  # "ready" or "fire"

# Create enemies
num_of_enemies = 6
enemies = []
for i in range(num_of_enemies):
    enemy = turtle.Turtle()
    enemy.color("red")
    enemy.shape("circle")
    enemy.penup()
    enemy.speed(0)
    x = -200 + (i * 80)
    y = 200
    enemy.setposition(x, y)
    enemies.append(enemy)

enemy_speed = 2

# Movement functions
def move_left():
    x = player.xcor() - player_speed
    if x < -260:
        x = -260
    player.setx(x)

def move_right():
    x = player.xcor() + player_speed
    if x > 260:
        x = 260
    player.setx(x)

def fire_bullet():
    global bullet_state
    if bullet_state == "ready":
        bullet_state = "fire"
        bullet.setposition(player.xcor(), player.ycor() + 15)
        bullet.showturtle()

def is_collision(t1, t2):
    distance = math.hypot(t1.xcor() - t2.xcor(), t1.ycor() - t2.ycor())
    return distance < 20

# Keyboard bindings
screen.listen()
screen.onkeypress(move_left, "Left")
screen.onkeypress(move_right, "Right")
screen.onkeypress(fire_bullet, "space")

# Main game loop
game_over = False
while not game_over:
    screen.update()

    for enemy in enemies:
        # Move the enemy horizontally
        x = enemy.xcor() + enemy_speed
        enemy.setx(x)

        # Reverse direction and move down when hitting borders
        if enemy.xcor() > 260 or enemy.xcor() < -260:
            for e in enemies:
                e.sety(e.ycor() - 30)
            enemy_speed *= -1

        # Check collision between bullet and enemy
        if is_collision(bullet, enemy):
            bullet.hideturtle()
            bullet_state = "ready"
            bullet.setposition(0, -400)
            # Respawn enemy at the top
            enemy.setposition(random.randint(-240, 240), random.randint(150, 230))
            # Update score
            score += 10
            score_pen.clear()
            score_pen.write(f"Score: {score}", align="left", font=("Arial", 14, "normal"))

        # Check collision between enemy and player or bottom border
        if is_collision(player, enemy) or enemy.ycor() < -230:
            player.hideturtle()
            enemy.hideturtle()
            game_over = True
            break

    # Move the bullet
    if bullet_state == "fire":
        bullet.sety(bullet.ycor() + bullet_speed)

    # Reset bullet when it reaches the top
    if bullet.ycor() > 270:
        bullet.hideturtle()
        bullet_state = "ready"

# Game Over text
game_over_pen = turtle.Turtle()
game_over_pen.color("red")
game_over_pen.penup()
game_over_pen.write("GAME OVER", align="center", font=("Arial", 24, "bold"))
game_over_pen.hideturtle()

screen.mainloop()