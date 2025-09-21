# --- Definir tamanho da tela primeiro ---
WIDTH, HEIGHT = 1020, 600
TITLE = "Batalhas da Música"



import pgzrun
from pgzero.builtins import Rect, Actor
from phase_one import PhaseOne
from boss_phase import BossPhase

# --- Efeito de bomba/raio para demonstração ---
bomb_effect = Actor("villain/projectile_ray/pumpeffect1", (WIDTH//2, HEIGHT//2))
show_bomb_effect_phase1 = False

# --- Menu button definitions (centralizados dinamicamente) ---
BTN_W, BTN_H = 300, 60
MENU_BUTTONS = [
    {"label": "Start Game", "action": "start"},
    {"label": "Music: ON", "action": "toggle_music"},
    {"label": "Exit", "action": "exit"},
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

    def draw(self):
        global screen
        if self.state == "menu":
            draw_menu(self.music_on)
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
    game.draw()
    # Desenha o vilão da boss_phase apenas na fase do chefe
    if game.state == "boss_phase":
        game.boss_phase.boss.draw()
    # Desenha o efeito de bomba na fase 1 se ativado
    if game.state == "phase_one" and show_bomb_effect_phase1:
        bomb_effect.draw()

def update(dt):
    game.update(dt)
    # Atualiza o vilão da boss_phase apenas na fase do chefe
    if game.state == "boss_phase":
        game.boss_phase.boss.update(dt, game.boss_phase.width)

def on_mouse_down(pos):
    game.on_mouse_down(pos)

def on_key_down(key):
    from pgzero import keyboard
    global show_bomb_effect_phase1
    # Exibe o efeito de bomba na fase 1 ao pressionar espaço
    if game.state == "phase_one" and key == keyboard.keys.SPACE:
        show_bomb_effect_phase1 = True
    game.on_key_down(key, keyboard.keys)

def draw_menu(music_on):
    global screen
    screen.clear()
    title_y = HEIGHT // 4
    screen.draw.text(
        "Batalhas da Música",
        center=(WIDTH//2, title_y),
        fontsize=60, color="orange", owidth=2, ocolor="black"
    )
    gap = 30
    total_h = len(MENU_BUTTONS) * BTN_H + (len(MENU_BUTTONS)-1)*gap
    start_y = (HEIGHT - total_h)//2 + 60
    for i, btn in enumerate(MENU_BUTTONS):
        label = btn["label"]
        if btn["action"] == "toggle_music":
            label = f"Music: {'ON' if music_on else 'OFF'}"
        x = (WIDTH - BTN_W)//2
        y = start_y + i*(BTN_H+gap)
        screen.draw.filled_rect(Rect((x, y), (BTN_W, BTN_H)), (60, 60, 120))
        screen.draw.text(label, center=(x + BTN_W//2, y + BTN_H//2), fontsize=36, color="white")
    # Salva as posições para clique
    for i, btn in enumerate(MENU_BUTTONS):
        btn["rect"] = ((WIDTH - BTN_W)//2, start_y + i*(BTN_H+gap), BTN_W, BTN_H)

    # (Removido) Não desenha mais o efeito de bomba/raio no menu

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

if False:
    screen = None  # type: ignore
