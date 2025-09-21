import pgzrun
from pgzero.builtins import Rect
from phase_one import PhaseOne
from boss_phase import BossPhase

WIDTH = 800
HEIGHT = 600
TITLE = "Batalhas da Música"

# --- Menu button definitions ---
MENU_BUTTONS = [
    {"label": "Start Game", "rect": (300, 220, 200, 50), "action": "start"},
    {"label": "Music: ON", "rect": (300, 290, 200, 50), "action": "toggle_music"},
    {"label": "Exit", "rect": (300, 360, 200, 50), "action": "exit"},
]

class Game:
    def __init__(self):
        self.state = "menu"
        self.phase_one = PhaseOne(WIDTH, HEIGHT, self.go_to_boss_phase)
        self.boss_phase = BossPhase(WIDTH, HEIGHT, self.go_to_menu)
        self.music_on = True

    def go_to_phase_one(self):
        self.state = "phase_one"
        self.phase_one.reset()

    def go_to_boss_phase(self):
        self.state = "boss_phase"
        self.boss_phase.reset()

    def go_to_menu(self):
        self.state = "menu"

    def draw(self, screen):
        if self.state == "menu":
            draw_menu(screen, self.music_on)
        elif self.state == "phase_one":
            self.phase_one.draw(screen)
        elif self.state == "boss_phase":
            self.boss_phase.draw(screen)

    def update(self, dt):
        if self.state == "phase_one":
            self.phase_one.update(dt)
        elif self.state == "boss_phase":
            self.boss_phase.update(dt)

    def on_mouse_down(self, pos):
        if self.state == "menu":
            handle_menu_click(pos, self)

    def on_key_down(self, key, keys):
        pass  # Pode ser expandido para controles de fases

game = Game()

def draw():
    game.draw(screen)

def update(dt):
    game.update(dt)

def on_mouse_down(pos):
    game.on_mouse_down(pos)

def on_key_down(key):
    from pgzero import keyboard
    game.on_key_down(key, keyboard.keys)

# --- Menu drawing and logic ---
def draw_menu(screen, music_on):
    screen.clear()
    screen.draw.text("Batalhas da Música", center=(WIDTH//2, 120), fontsize=60, color="orange", owidth=2, ocolor="black")
    for i, btn in enumerate(MENU_BUTTONS):
        label = btn["label"]
        if btn["action"] == "toggle_music":
            label = f"Music: {'ON' if music_on else 'OFF'}"
        x, y, w, h = btn["rect"]
        screen.draw.filled_rect(Rect((x, y), (w, h)), (60, 60, 120))
        screen.draw.text(label, center=(x + w//2, y + h//2), fontsize=36, color="white")

def handle_menu_click(pos, game):
    for btn in MENU_BUTTONS:
        x, y, w, h = btn["rect"]
        if x <= pos[0] <= x + w and y <= pos[1] <= y + h:
            if btn["action"] == "start":
                game.go_to_phase_one()
            elif btn["action"] == "toggle_music":
                game.music_on = not game.music_on
            elif btn["action"] == "exit":
                import sys
                sys.exit(0)
            break
