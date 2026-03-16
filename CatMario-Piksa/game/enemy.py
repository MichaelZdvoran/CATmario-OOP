import pygame
import random
from config import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, platform, width=32, height=32, speed=2, color=(200,20,20),
                 change_prob=0.02, edge_padding=8):
        """
        platform: instance Platform - enemy patroluje po této platformě
        width/height: rozměry enemy
        speed: rychlost pohybu (px/frame)
        change_prob: pravděpodobnost obrácení směru v každém update (náhodné otáčení)
        edge_padding: kolik px od okrajů platformy se enemy nepohybuje (prevence pádu)
        """
        super().__init__()
        self.platform = platform
        self.image = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.rect(self.image, color, (0, 0, width, height))
        self.rect = self.image.get_rect()
        # umístíme enemy na plošinu (středně vlevo)
        self.rect.bottom = platform.rect.top
        self.rect.x = platform.rect.left + edge_padding

        # náhodný počáteční směr
        if random.random() < 0.5:
            self.vx = speed
        else:
            self.vx = -speed

        # limity patrolování (včetně okrajů platformy, s paddingem)
        self.left_limit = platform.rect.left + edge_padding
        self.right_limit = platform.rect.right - self.rect.width - edge_padding

        # pravděpodobnost náhodného otočení v každém kroku a vnitřní časovač (volitelně)
        self.change_prob = change_prob
        # drobná variace rychlosti pro pestrost
        self.speed = abs(speed)
        if self.speed == 0:
            self.speed = 1

    def update(self, *args, **kwargs):
        # stále držíme enemy na vrchu platformy (pro případ drobných posunů)
        self.rect.bottom = self.platform.rect.top

        # náhodné otočení směru s určitou pravděpodobností
        if random.random() < self.change_prob:
            self.vx = -self.vx

        # posun
        self.rect.x += self.vx

        # pokud jsme narazili na limit platformy, nastavíme pozici a otočíme směr
        if self.rect.x <= self.left_limit:
            self.rect.x = self.left_limit
            self.vx = abs(self.vx) or self.speed
        elif self.rect.x >= self.right_limit:
            self.rect.x = self.right_limit
            self.vx = -abs(self.vx) or -self.speed

        # občasná drobná korekce rychlosti (malá náhodná změna pro živost)
        if random.random() < 0.01:
            # +-20% variace
            factor = 1 + (random.random() - 0.5) * 0.4
            self.vx = int(self.vx / abs(self.vx)) * max(1, int(self.speed * factor))

    def draw(self, screen):
        screen.blit(self.image, self.rect)