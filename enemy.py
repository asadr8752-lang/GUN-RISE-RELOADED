#ASAD RASHEED
import pygame, math, random
from collisions import Explosion
class EnemyManager(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.enemies = []
        self.starttime = pygame.time.get_ticks()
        self.secondstime = 0
        self.image_enemy = pygame.image.load("ASSETS/enemyimage.png")
        self.image_enemy = pygame.transform.scale_by(self.image_enemy, 0.09)
        self.score = 0
        self.explosion = Explosion()
        self.enemy_info = {}
        
    def spawn_enemy(self, player_pos):
        ex = random.choice([0, 1000])
        ey = random.randint(0, 500)
        px, py = player_pos

        dx = px - ex
        dy = py - ey
        dist = math.sqrt(dx**2 + dy**2)
        speed = random.uniform(2.0, 3.0)

        dx_speed = speed * dx / dist
        dy_speed = speed * dy / dist

        angle = math.atan2(dy, dx)
        angle_deg = math.degrees(angle)
        rotated_enemy = pygame.transform.rotate(self.image_enemy, -angle_deg)

        self.enemy_info = {
            "pos": pygame.FRect(ex, ey, 70, 70),
            "speed": (dx_speed, dy_speed),
            "rotation": rotated_enemy,
        }

        self.enemies.append(self.enemy_info)

    def update(self, player_rect, bulletmanager):
        self.secondstime = (pygame.time.get_ticks() - self.starttime) // 1000
        if self.secondstime >= 0.1:
            self.spawn_enemy(player_rect.center)
            self.starttime = pygame.time.get_ticks()
        for enemy in self.enemies[:]:
            enemy["pos"].x += enemy["speed"][0]
            enemy["pos"].y += enemy["speed"][1]
            enemy_rect = enemy["pos"]

            for bullet in bulletmanager.bullets[:]:
                if bullet["pos"].colliderect(enemy_rect):
                    self.score += 250
                    bulletmanager.explosion.collided = True
                    bulletmanager.explosion.fire(enemy["pos"].centerx, enemy["pos"].centery)
                    self.enemies.remove(enemy)
                    bulletmanager.bullets.remove(bullet)
                    break

            if enemy_rect.colliderect(player_rect):
                return False
        return True


    def restartenemy(self):
        self.enemies = []
        self.starttime = pygame.time.get_ticks()
        self.secondstime = 0
        self.explosion = Explosion()
        self.enemy_info = {}

    def draw_enemy(self, screen):
        for enemy in self.enemies:
            image = enemy["rotation"]
            rect = image.get_rect(center=enemy["pos"].center)
            screen.blit(image, rect)
