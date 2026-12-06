#ASAD RASHEED
import pygame, math
from collisions import Explosion

class BulletManager(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.bullets = []
        self.bullet_speed = 30
        self.bullet_image = pygame.image.load("ASSETS/bullet.png")
        self.bullet_image = pygame.transform.scale_by(self.bullet_image, 0.025)
        self.rect = self.bullet_image.get_frect()
        self.pistol_sound = pygame.mixer.Sound("SOUNDS/pistol_sound.mp3")
        self.weapon = "pistol"
        self.shoot_timer = 0
        
        #bring in the explosion to manage all collisions with bullets and eneemy
        self.explosion = Explosion()
        
    def bulletreset(self):
        self.bullets = []
        self.bullet_speed = 30
        self.shoot_timer = 0
        
    def fire(self, player_pos):
        if self.shoot_timer > 0:
            return
            
        if self.weapon == "pistol":
            self.shoot_timer = 60  
        elif self.weapon == "ar":
            self.shoot_timer = 8 
        elif self.weapon == "smg":
            self.shoot_timer = 5 
        self.pistol_sound.play()
        bullet_x, bullet_y = player_pos
        mouse_x, mouse_y = pygame.mouse.get_pos()

        hx = mouse_x - bullet_x
        hy = mouse_y - bullet_y
        
        distance = math.sqrt(hx**2 + hy**2)
        speed_x = self.bullet_speed * hx / distance
        speed_y = self.bullet_speed * hy / distance

        angle = math.atan2(hy, hx)
        angle_deg = math.degrees(angle)
        rotated_bullet = pygame.transform.rotate(self.bullet_image, -angle_deg)

        bullet_info = {
            "pos": pygame.FRect(bullet_x, bullet_y, 10, 10),
            "speed": (speed_x, speed_y),
            "rotation": rotated_bullet
        }
        self.bullets.append(bullet_info)

    def updatebullet(self):
        
        if self.shoot_timer > 0:
            self.shoot_timer -= 1
            
        for bullet in self.bullets:
            bullet["pos"].x += bullet["speed"][0]
            bullet["pos"].y += bullet["speed"][1]
            if bullet["pos"].x > 1000 or bullet["pos"].y > 700 or bullet["pos"].x < 0 or bullet["pos"].y < 0:
                self.explosion.collided = True
                self.explosion.fire(bullet["pos"].x, bullet["pos"].y)
                self.bullets.remove(bullet)
                
    def draw(self, screen):
        for bullet in self.bullets:
            screen.blit(bullet["rotation"], bullet["pos"])