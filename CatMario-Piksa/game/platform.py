import pygame
from config import *

class Platform(pygame.sprite.Sprite):
    """
    Třída Platform - představuje jednu platformu (zelenou plošinu)
    
    Co je platforma?
    - Zelený obdélník, na kterém hráč může stát
    - Statický objekt (nepohybuje se)
    - Hráč na ni může skákat a stát
    
    Dědičnost:
    - Dědí od pygame.sprite.Sprite
    - Sprite = základní herní objekt v Pygame
    - Díky tomu máme metody jako .image, .rect automaticky
    """

    def __init__(self, x, y, width, height):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(PLATFORM_COLOR)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

        """
        Konstruktor platformy - vytvoří jednu platformu
        
        Parametry:
            x: Pozice levého horního rohu (osa X, zleva doprava)
            y: Pozice levého horního rohu (osa Y, shora dolů)
            width: Šířka platformy v pixelech
            height: Výška platformy v pixelech
        
        Příklad:
            Platform(100, 500, 200, 20)
            - Vytvoří platformu na pozici X=100, Y=500
            - Šířka 200px, výška 20px
            - Bude to "dlouhý tenký" obdélník
        """
        
    def draw(self, screen):
        screen.blit(self.image, self.rect)

    @classmethod
    def create_level(cls, platform_group, all_sprites,
                     ground_height=40,
                     platform_width=120,
                     platform_height=20,
                     safety_factor=0.9):
        """
        Vytvoří dvě platformy umístěné ve výšce, kterou hráč dokáže doskočit.
        - platform_group, all_sprites: pygame.sprite.Group do kterých se platformy přidají
        - ground_height: výška země (aby se platformy umístily nad zemí)
        - platform_width/height: rozměry vytvořených platforem
        - safety_factor: zmenší efektivní maximální výšku (aby to bylo pohodlně dosažitelné)
        """
        # spočítáme přibližnou maximální výšku skoku (v^2/(2*g))
        try:
            max_jump = (JUMP_POWER ** 2) / (2 * GRAVITY)
        except Exception:
            max_jump = 150  # fallback

        # umístění Y tak, aby platforma byla pod maximální výškou skoku (nad zemí)
        y = int(SCREEN_HEIGHT - ground_height - max_jump * safety_factor - platform_height)
        y = max(40, min(y, SCREEN_HEIGHT - ground_height - platform_height - 10))

        # dvě platformy doleva a doprava (v rozumné vzdálenosti od sebe)
        x1 = max(0, SCREEN_WIDTH // 4 - platform_width // 2)
        x2 = min(SCREEN_WIDTH - platform_width, 3 * SCREEN_WIDTH // 4 - platform_width // 2)

        p1 = cls(x1, y, platform_width, platform_height)
        p2 = cls(x2, y, platform_width, platform_height)

        platform_group.add(p1, p2)
        all_sprites.add(p1, p2)

        return [p1, p2]