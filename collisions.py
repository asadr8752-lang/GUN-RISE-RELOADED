#ASAD RASHEED
import pygame
import os
class Explosion(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.explosion_images = []
        self.frame_index = 0
        self.collided = False
        self.new_x = 0
        self.new_y = 0
        self.enemy_explosion = pygame.mixer.Sound("SOUNDS/explosion_sound.mp3")
        #instead of having  amillion line sof image load finna use  uterations
        for i in range(32):
            image = pygame.image.load(f"Split_images/bullets_{i+1}.png")
            image = pygame.transform.scale_by(image, 0.3)
            self.explosion_images.append(image)
        #start from first o make sure nothing is skipped and fix it up
        self.explosion_image = self.explosion_images[0]
        self.explosion_image = pygame.transform.scale_by(self.explosion_image, 10)
        self.explosion_rect = self.explosion_image.get_rect()

    def fire(self, collided_x, collided_y):
        #recive x and y value from bullets after collision
        self.new_x = collided_x
        self.new_y = collided_y
        self.frame_index = 0
        self.collided = True
        # Play sound only once when explosion starts
        self.enemy_explosion.play()

    def update(self):
        #lesson stuff for aniimation
        if self.collided:
            self.frame_index += 1
            if self.frame_index >= len(self.explosion_images):
                self.frame_index = 0
                self.collided = False
            self.explosion_image = self.explosion_images[self.frame_index]
    def draw(self, screen):
        if self.collided:
            screen.blit(self.explosion_image, (self.new_x - 38.4, self.new_y - 38.4))
