#ASAD RASHEED
import pygame
import pygame.freetype
class GameStates():
    def __init__(self):
        self.game_state = "Homepage"
        self.selected_option = "START"
        self.keys = pygame.image.load("ASSETS/keys.png")
        self.keys = pygame.transform.scale_by(self.keys, (0.5))
        self.font = pygame.freetype.Font(None, 50)

        self.over = pygame.image.load("ASSETS/ENDING.png")

        self.homepage = pygame.image.load("ASSETS/Homepage.png")
        self.guide = pygame.image.load("ASSETS/GUIDE.png")
        self.rectStart = pygame.Rect(0, 0, 270, 105)
        self.rectStart.center = (500, 528)

        self.rectGuide = pygame.Rect(0, 0, 270, 80)
        self.rectGuide.center = (178, 630)

        self.rectSHOP = pygame.Rect(0, 0, 270, 83)
        self.rectSHOP.center = (801, 630)


        self.scoreshadow = pygame.Rect(50, 27, 820, 50)
        
        self.outline = pygame.Rect(0, 0, 273, 105)
        self.outline.topleft = self.rectStart.topleft

        self.rectHOME = pygame.Rect(0, 0, 0, 0)


        self.shop = pygame.image.load("ASSETS/SHOP.png")
        self.BUYAR = pygame.Rect(0, 0, 100, 50)
        self.BUYAR.center = (400, 450)

        self.BUYSMG = pygame.Rect(0, 0, 100, 50)
        self.BUYSMG.center = (400, 230)

        self.HOMESHOP = pygame.Rect(0, 0, 270, 105)
        self.HOMESHOP.center = (150, 600)
        
        self.mouse = pygame.image.load("ASSETS/mouse.png")
        self.mouse = pygame.transform.scale_by(self.mouse, 0.01)
    def draw(self, screen):
        if self.game_state == "Homepage":
            screen.fill((	(54, 54, 54)))
            screen.blit(self.homepage, (0, 0))
            screen.blit(self.keys, (35, 350))
            pygame.draw.rect(screen, (115,115,115), self.rectStart, border_radius=20)
            self.font.render_to(screen, (self.rectStart.left + 54, self.rectStart.top + 35), f"START", (84, 84, 84))
            pygame.draw.rect(screen, (115,115,115), self.rectGuide, border_radius=20)
            self.font.render_to(screen, (self.rectGuide.left + 54, self.rectGuide.top + 25), f"GUIDE", (84, 84, 84))
            pygame.draw.rect(screen, (115,115,115), self.rectSHOP, border_radius=20)
            self.rectSHOP = pygame.Rect(0, 0, 270, 83)
            self.rectSHOP.center = (801, 630)
            self.font.render_to(screen, (self.rectSHOP.left + 65, self.rectSHOP.top + 25), f"SHOP", (84, 84, 84))
            pygame.draw.rect(screen, (60, 60, 60), self.outline, 10, border_radius=20)

        elif self.game_state == "started":
            screen.fill((	(54, 54, 54)))
            pygame.draw.rect(screen, (100, 100, 100), self.scoreshadow, border_radius=50)

        elif self.game_state == "guide":
            screen.fill((	(54, 54, 54)))
            screen.blit(self.guide, (0, 0))
            self.rectSHOP = pygame.Rect(26, 266, 143, 364)
            pygame.draw.rect(screen, (48, 45, 45), self.rectSHOP, border_radius=30)
            screen.blit(self.mouse, (20, 20))
            self.rectHOME = pygame.Rect(26, 67, 143, 264)
            pygame.draw.rect(screen, (115, 115, 115), self.rectHOME, border_radius=30)
            self.font.render_to(screen, (75, 120), f"HOME", (84, 84, 84), rotation=270)
            self.font.render_to(screen, (75, 400), f"SHOP", (84, 84, 84), rotation=270)
        
        elif self.game_state == "OVER":
            screen.fill((54, 54, 54))
            screen.blit(self.over, (0, 0))
            
            pygame.draw.rect(screen, (115,115,115), self.rectStart, border_radius=20)
            self.font.render_to(screen, (self.rectStart.left + 25, self.rectStart.top + 35), f"RESTART", (84, 84, 84))

            pygame.draw.rect(screen, (115,115,115), self.rectGuide, border_radius=20)
            self.font.render_to(screen, (self.rectGuide.left + 54, self.rectGuide.top + 25), f"GUIDE", (84, 84, 84))
            
            pygame.draw.rect(screen, (115,115,115), self.rectSHOP, border_radius=20)
            self.rectSHOP = pygame.Rect(0, 0, 270, 83)
            self.rectSHOP.center = (801, 630)
            self.font.render_to(screen, (self.rectSHOP.left + 65, self.rectSHOP.top + 25), f"SHOP", (84, 84, 84))
            pygame.draw.rect(screen, (60, 60, 60), self.outline, 10, border_radius=20)
        
        elif self.game_state == "shop":
            screen.fill((54, 54, 54))
            screen.blit(self.shop, (0, 0))
            screen.blit(self.mouse, (20, 20))
            pygame.draw.rect(screen, (54, 54, 54), self.BUYAR)
            self.font.render_to(screen, (self.BUYAR.left + 30, self.BUYAR.top + 20), f"BUY", (255, 255, 255), size=20)
            pygame.draw.rect(screen, (54, 54, 54), self.BUYSMG)
            self.font.render_to(screen, (self.BUYSMG.left + 30, self.BUYSMG.top + 20), f"BUY", (255, 255, 255), size=20)

            self.font.render_to(screen, (515, 220), f"15000 PTS", (255, 255, 255), size=30)
            self.font.render_to(screen, (515, 440), f"7000 PTS", (255, 255, 255), size=30)
            pygame.draw.rect(screen, (115, 115, 115), self.HOMESHOP, border_radius=30)
            self.font.render_to(screen, (self.HOMESHOP.left + 54, self.HOMESHOP.top + 35), f"HOME", (84, 84, 84))