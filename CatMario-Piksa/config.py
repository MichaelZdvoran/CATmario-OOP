SCREEN_HEIGHT = 600
SCREEN_WIDTH = 800


SKY_BLUE = (135, 206, 235)
FPS = 60

PLATFORM_COLOR = (139, 69, 19)

PLAYER_WIDTH = 40
PLAYER_HEIGHT = 40
PLAYER_COLOR = (255, 50, 50)   
PLAYER_SPEED = 5
JUMP_POWER = 15

GRAVITY = 0.8

# Nastavení pro platformy / level design
# Výška "země" (ground) — použij v Game při vytváření ground platformy
GROUND_HEIGHT = 40

# Výchozí rozměry vytvořených platforem
PLATFORM_WIDTH = 180
PLATFORM_HEIGHT = 20

# Bezpečnostní faktor: použije se při výpočtu Y platformy z maximální výšky skoku
# (0.9 = platforma bude na 90% maximální výšky, tedy pohodlně dosažitelná)
PLATFORM_SAFETY_FACTOR = 0.7

# Odsazení od bočních okrajů a přibližná vzdálenost mezi platformami
PLATFORM_MARGIN_X = 20
PLATFORM_SPACING = 200

# Coin (mince) nastavení
COIN_COLOR = (255, 215, 0)   # zlatá
COIN_SIZE = 16               # průměr mince v pixelech