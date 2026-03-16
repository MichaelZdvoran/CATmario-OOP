from os import name
import pygame
from config import *
from game.player import Player
from game.platform import Platform
from game.coin import Coin
from game.enemy import Enemy

class Game:
    def __init__(self, screen):
        self.screen = screen
        self.clock = pygame.time.Clock()
        self.running = True
        self.won = False

        self.all_sprites = pygame.sprite.Group()
        self.platform = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()

        self.player = Player(100, 100)
        self.all_sprites.add(self.player)

        # ground jako platforma používající konstantu GROUND_HEIGHT
        ground = Platform(0, SCREEN_HEIGHT - GROUND_HEIGHT, SCREEN_WIDTH, GROUND_HEIGHT)
        self.platform.add(ground)
        self.all_sprites.add(ground)

        # vytvoří dvě přístupné platformy ve výšce dosažitelné skokem
        platforms = Platform.create_level(
            self.platform,
            self.all_sprites,
            ground_height=GROUND_HEIGHT,
            platform_width=PLATFORM_WIDTH,
            platform_height=PLATFORM_HEIGHT,
            safety_factor=PLATFORM_SAFETY_FACTOR
        )

        # na každou platformu přidej jednu minci těsně nad ní a jednoho enemy
        for p in platforms:
            coin_x = p.rect.centerx
            coin_y = p.rect.top - (COIN_SIZE // 2) - 6
            coin = Coin(coin_x, coin_y)
            self.coins.add(coin)
            self.all_sprites.add(coin)

            enemy = Enemy(p, width=32, height=32, speed=2)
            self.enemies.add(enemy)
            self.all_sprites.add(enemy)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            # ovládání hráče je řešeno v Player.update přes key.get_pressed()
            # nic dalšího tady nepotřebujeme

    def update(self):
        game_over = self.player.update(self.platform)
        if game_over:
            self.won = False
            self.running = False
            return

        # aktualizuj enemy (patrol)
        self.enemies.update()

        # sbírání mincí: odstraníme minci při kolizi s hráčem
        collected = pygame.sprite.spritecollide(self.player, self.coins, dokill=True)
        if collected:
            print(f"Sebral jsi minci: {len(collected)}")

        # kolize s enemymy -> pokud hráč na ně skočí (stomp) enemy zmizí, jinak hráč zemře
        collided_enemies = pygame.sprite.spritecollide(self.player, self.enemies, dokill=False)
        for enemy in collided_enemies:
            stomp_threshold = 12
            if self.player.velocity_y > 0 and (self.player.rect.bottom - enemy.rect.top) <= stomp_threshold:
                # stomp - odstraníme enemy a odrazíme hráče
                enemy.kill()
                if enemy in self.all_sprites:
                    self.all_sprites.remove(enemy)
                if enemy in self.enemies:
                    self.enemies.remove(enemy)
                self.player.velocity_y = - (JUMP_POWER * 0.8)
                self.player.on_ground = False
            else:
                # jiná kolize => konec hry
                self.won = False
                self.running = False
                return

        # pokud nejsou žádné mince, hra končí (vyhrál)
        if len(self.coins) == 0:
            self.won = True
            self.running = False

    def draw(self):
        self.screen.fill(SKY_BLUE)
        for sprite in self.all_sprites:
            sprite.draw(self.screen)
        pygame.display.flip()

    def run(self):
        self.running = True
        # hlavní herní smyčka
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def show_start_menu(self):
        """Zobrazí start menu. Vrací True když hráč chce startovat, False když chce ukončit."""
        font_title = pygame.font.SysFont(None, 72)
        font_sub = pygame.font.SysFont(None, 28)
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return True
                    if event.key == pygame.K_ESCAPE:
                        return False

            self.screen.fill(SKY_BLUE)
            title_surf = font_title.render("Kočičárna", True, (10, 10, 10))
            instr_surf = font_sub.render("Stiskni SPACE pro start, ESC pro ukončení", True, (10, 10, 10))
            self.screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 40)))
            self.screen.blit(instr_surf, instr_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 20)))
            pygame.display.flip()
            self.clock.tick(30)
        return False

    def show_end_menu(self):
        """Zobrazí end menu. Vrací True když hráč chce restartovat, False když chce ukončit."""
        font_title = pygame.font.SysFont(None, 64)
        font_sub = pygame.font.SysFont(None, 28)
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    return False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        return True
                    if event.key == pygame.K_ESCAPE:
                        return False

            self.screen.fill(SKY_BLUE)
            if self.won:
                title = "You win!"
            else:
                title = "Game over"
            title_surf = font_title.render(title, True, (10, 10, 10))
            instr_surf = font_sub.render("SPACE = restart, ESC = konec", True, (10, 10, 10))
            self.screen.blit(title_surf, title_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 20)))
            self.screen.blit(instr_surf, instr_surf.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 30)))
            pygame.display.flip()
            self.clock.tick(30)
        return False
