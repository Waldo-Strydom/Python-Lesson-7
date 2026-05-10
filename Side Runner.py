import pygame
import random

# colours
#rbg
white = (255,255,255)
red = (255,0,0)
green = (0,255,0)

score = 0
run = True
time = 0

pygame.init()

width, height = 1000,800
#Main window/surface
display_surface = pygame.display.set_mode((width, height))
pygame.display.set_caption("Side runner")

font_style = pygame.font.SysFont("Times New Roman", 50)
clock = pygame.time.Clock()

player_size = 50
# Vector tuple
player_direction = pygame.math.Vector2(0,0)
player_speed = 300

vel_y = 0
gravity = 800
jump_force = -400
ground_y = height
# Float rect
#x,y,width,height
player = pygame.FRect(width/2, ground_y-player_size, player_size, player_size)

# Obstacles
obsticle_list = []
obstacle_size = 25
obstacle_speed = 300

# Spawn timer
spawn_timer = 0
#Returns a random float between a and b.
next_spawn_time = random.uniform(0.5, 2.0)

def draw(dt):
    global run
    display_surface.fill(white)
    #True = Antialiasing(Smooths the edges of the characters by blending pixels, reducing "jagged" or staircase-like effects.)
    msg = font_style.render(f"Score: {score}", True, red)
    display_surface.blit(msg, [width / 6, height / 3])

    # Loop over a COPY so removing works safely
    #uses a copy
    for obstacle in obsticle_list[:]:

        obstacle["x"] -= obstacle_speed * dt
        obstacle["frect"].x = obstacle["x"]

        pygame.draw.rect(display_surface, green, obstacle["frect"])

        # Remove off-screen obstacles
        if obstacle["x"] < -obstacle_size:
            obsticle_list.remove(obstacle)

        # Collision
        if obstacle["frect"].colliderect(player):
            run = False

    pygame.draw.rect(display_surface, red, player)

    pygame.display.update()

def main():

    global run, player_direction, vel_y, spawn_timer, next_spawn_time, time, score

   

    while run:

        dt = clock.tick(60) / 1000

        time+=1
        if time==60:
            time=0
            score+=1

        # EVENTS
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        # INPUT
        keys = pygame.key.get_pressed()

        player_direction.x = 0

        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            player_direction.x = 1

        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            player_direction.x = -1

        # Jump
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and player.bottom >= ground_y:
            vel_y = jump_force

        # Gravity
        vel_y += gravity * dt
        player.y += vel_y * dt

        # Ground collision
        if player.bottom >= ground_y:
            player.bottom = ground_y
            vel_y = 0

        # Horizontal movement
        player.x += player_direction.x * player_speed * dt

        # -------------------------
        # RANDOM OBSTACLE SPAWNING
        # -------------------------

        spawn_timer += dt

        if spawn_timer >= next_spawn_time:

            obstacle = pygame.FRect(
                width,
                ground_y - obstacle_size,
                obstacle_size,
                obstacle_size
            )

            obstacle_dir = {
                "frect": obstacle,
                "x": width
            }

            obsticle_list.append(obstacle_dir)

            # Reset timer
            spawn_timer = 0

            # Random time until next obstacle
            next_spawn_time = random.uniform(0.9, 3.5)

        draw(dt)

    pygame.quit()
# is a common Python idiom used to control what happens when a script is run directly versus when it is imported as a module.
#if __name__ == "__main__":, you ensure that the code inside that block—usually the main() function—only executes when you run the script itself, not when someone else imports your functions or classes.
if __name__ == "__main__":
    main()