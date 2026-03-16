import pygame
from config import *

class Coin(pygame.sprite.Sprite):
    def __init__(self, x, y, size=COIN_SIZE, color=COIN_COLOR):
        super().__init__()
        self.size = size
        self.color = color
        # vytvoříme povrch se zakulacenou mincí
        self.image = pygame.Surface((size, size), pygame.SRCALPHA)
        pygame.draw.circle(self.image, self.color, (size//2, size//2), size//2)
        self.rect = self.image.get_rect()
        # umístíme střed na x,y
        self.rect.center = (x, y)

    def draw(self, screen):
        screen.blit(self.image, self.rect)