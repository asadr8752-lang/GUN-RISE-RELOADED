#ASAD RASHEED
import pygame, random
import pygame.freetype
from player import *
from bullet import BulletManager
from enemy import EnemyManager
from game_state import GameStates
# setup
pygame.init()
screen = pygame.display.set_mode((1000, 700))
pygame.display.set_caption('Bullet Game')
clock = pygame.time.Clock()
font = pygame.freetype.Font(None, 30)
running = True

# var for classes from other files
player = Player(500, 350)
bulletmanager = BulletManager()
enemymanager = EnemyManager()
States = GameStates()

# time
start_time = pygame.time.get_ticks()
mouse_pos = None
hit = False
seconds = -2
last_hit_time = 0

# health
healthx = 400
healthstatus = pygame.Rect(0, 0, healthx, 70)
healthstatus.center = (500, 600)
healthbar = pygame.Rect(0, 0, 404, 74)
healthbar.center = (500, 635)
keys = None

mouse_pressed = False

#sounds
selection_sound = pygame.mixer.Sound("SOUNDS/selection_sound.mp3")
selected_sound = pygame.mixer.Sound("SOUNDS/selected_sound.mp3")
buy_gun = pygame.mixer.Sound("SOUNDS/buygun.mp3")
pygame.mixer.music.load("SOUNDS/MENU_SOUND.mp3")
pygame.mixer.music.play(-1)
def update():
    global running, mouse_pos, healthstatus, healthx, hit, seconds, start_time, last_hit_time, keys, mouse_pressed
    keys = pygame.key.get_pressed()
    mouse_pressed = pygame.mouse.get_pressed()
    if States.game_state == "started":
        seconds = (pygame.time.get_ticks() - start_time) // 1000
        player.update()
        bulletmanager.updatebullet()
        bulletmanager.explosion.update()

        current_time = pygame.time.get_ticks()
        if enemymanager.update(player.rect, bulletmanager) == False:
            if current_time - last_hit_time > 1000:
                healthx = max(0, healthx - 130)
                last_hit_time = current_time
                if healthx == 0:
                    States.game_state = "OVER"
        else:
            healthx = min(400, healthx + 0.1)

        healthstatus = pygame.Rect(0, 0, healthx, 70)
        healthstatus.topleft = (300, 600)
    if seconds >= 59:
        States.game_state = "OVER"
        start_time = pygame.time.get_ticks()
    mouse_pos = pygame.mouse.get_pos()
    if States.game_state == "Homepage" or States.game_state == "OVER":
        if keys[pygame.K_w]:
            States.selected_option = "START"
            States.outline = pygame.Rect(0, 0, 273, 105)
            States.outline.topleft = States.rectStart.topleft
        elif keys[pygame.K_d]:
            States.selected_option = "SHOP"
            States.outline = pygame.Rect(0, 0, 270, 83)
            States.outline.topleft = States.rectSHOP.topleft
        elif keys[pygame.K_a]:
            States.selected_option = "GUIDE"
            States.outline = pygame.Rect(0, 0, 270, 80)
            States.outline.topleft = States.rectGuide.topleft

        if keys[pygame.K_RETURN] and States.selected_option == "START":
            if States.game_state == "Homepage":
                States.game_state = "started"
                start_time = pygame.time.get_ticks()
                pygame.mixer.music.pause()
            elif States.game_state == "OVER":
                pygame.mixer.music.pause()
                enemymanager.restartenemy()
                bulletmanager.bulletreset()
                healthx = 400
                start_time = pygame.time.get_ticks()
                States.game_state = "started"
        if keys[pygame.K_RETURN] and States.selected_option == "GUIDE":
            States.game_state = "guide"
        if keys[pygame.K_RETURN] and States.selected_option == "SHOP":
            States.game_state = "shop"


    if States.game_state == "guide":
        if States.rectHOME.collidepoint(mouse_pos):
            States.selected_option = "home"
            if mouse_pressed[0]:
                States.game_state = "Homepage"

        elif States.rectSHOP.collidepoint(mouse_pos):
            States.selected_option = "shop"
            if mouse_pressed[0]:
                States.game_state = "shop"
                
    if States.game_state == "shop":
        if States.BUYAR.collidepoint(mouse_pos):
            if mouse_pressed[0]:
                if enemymanager.score >= 7000:
                    enemymanager.score = enemymanager.score - 7000
                    bulletmanager.weapon = "ar"
                    buy_gun.play()

        if States.BUYSMG.collidepoint(mouse_pos):
            if mouse_pressed[0]:
                if enemymanager.score >= 15000:
                    enemymanager.score = enemymanager.score - 15000
                    print(True)
                    bulletmanager.weapon = "smg"
                    buy_gun.play()

                
    if States.HOMESHOP.collidepoint(mouse_pos):
        if mouse_pressed[0]:
            States.game_state = "Homepage"
    print(States.game_state)
def draw():
    screen.fill(((54, 54, 54)))
    # Handle music state
    if States.game_state == "OVER":
        pygame.mixer.music.unpause()
    States.draw(screen)
    if States.game_state == "started":
        bulletmanager.draw(screen)
        player.draw(screen)
        bulletmanager.explosion.draw(screen)
        enemymanager.draw_enemy(screen)
        font.render_to(screen, (70, 40), f"Time: {seconds}", (255, 255, 255))
        font.render_to(screen, (230, 40), f"Score: {enemymanager.score}", (255, 255, 255))
        font.render_to(screen, (500, 40), f"EQUIPPED GUN: {bulletmanager.weapon}", (255, 255, 255))
        font.render_to(screen, (70, 625), f"HEALTH", (255, 255, 255), size=40)
        pygame.draw.rect(screen, (255, 255, 255), healthbar, 1)
        pygame.draw.rect(screen, (102,146,61), healthstatus)
    elif States.game_state == "OVER":
        font.render_to(screen, (700, 450), f"{enemymanager.score} PTS", (48, 45, 45), size=50)
    elif States.game_state == "shop":
         font.render_to(screen, (447, 514), f":    {enemymanager.score}", (255, 255, 255))
         font.render_to(screen, (463, 550), f":    {bulletmanager.weapon}", (255, 255, 255))
    pygame.display.flip()

# game loop
def main():
    global running, seconds
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if States.game_state == "started":
                    bulletmanager.fire(player.rect.center)

            if States.game_state == "Homepage" or States.game_state == "OVER":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_a or event.key == pygame.K_w or event.key == pygame.K_d:
                        selection_sound.play()
                    elif event.key == pygame.K_RETURN:
                        selected_sound.play()
        update()
        draw()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
