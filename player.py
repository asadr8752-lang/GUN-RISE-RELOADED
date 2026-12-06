#ASAD RASHEED
import pygame, math
class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        #imahe stuff
        self.original_image = pygame.image.load("ASSETS/player.png").convert_alpha()
        self.original_image = pygame.transform.scale_by(self.original_image, 0.1)
        self.image = self.original_image
        self.rect = self.image.get_bounding_rect()
        self.start_x = x
        self.start_y = y
        
    def update(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_a]:
            self.rect.x -= 5
            print("a")
        if keys[pygame.K_d]:
            self.rect.x += 5
            print("d")
        if keys[pygame.K_w]:
            self.rect.y -= 5
            print("w")
        if keys[pygame.K_s]:
            self.rect.y += 5
            print("s")
        if self.rect.right > 1000:
            self.rect.right = 1000
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.top < 100:
            self.rect.top = 100
        if self.rect.bottom > 600:
            self.rect.bottom = 600
        mouse_x, mouse_y = pygame.mouse.get_pos()
        #math to get x and y
        distance_x = mouse_x - self.rect.centerx
        distance_y = mouse_y - self.rect.centery
        #inverse tan to find angle to rotate image towards mouse. tan -1 (y/x)
        angle = math.degrees(math.atan2(-distance_y, distance_x))
        old_center = self.rect.center
        self.image = pygame.transform.rotate(self.original_image, angle + 90)
        self.rect = self.image.get_rect()
        self.rect.center = old_center

    def draw(self, screen):
        screen.blit(self.image, self.rect)