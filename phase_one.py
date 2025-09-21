# Primeira fase: guitarrista
# TODO: Implementar lógica da primeira fase


from pgzero.builtins import Actor, keyboard
import pygame
import random

# --- Escala global ---
SCALE_FACTOR = 0.4  # ajuste único para herói, notas, vilão

# --- Caminhos globais para imagens (sem duplo ponto e sem .png) ---
IMG_HERO = "hero/hero1"
IMG_HERO_WALK = [
    "hero/heromove1.png",
    "hero/heromove2.png",
    "hero/heromove3.png"
]
IMG_NOTE = [
    "notes/noteeffect1",
    "notes/noteeffect2",
    "notes/noteeffect3",
    "notes/notefallingfromthesky"
]
IMG_BG = [
    "background/manha.png",
    "background/tarde.png",
    "background/noite.png"
]



class Player(Actor):
    """ O herói guitarrista. """
    def __init__(self, pos):
        super().__init__(IMG_HERO, pos)
        # Escala o sprite principal
        w, h = self._surf.get_size()
        self._surf = pygame.transform.smoothscale(self._surf, (int(w*SCALE_FACTOR), int(h*SCALE_FACTOR)))
        self._orig_surf = self._surf
        # Escala os frames de caminhada
        self.walk_frames = []
        for frame in IMG_HERO_WALK:
            surf = Actor(frame, pos)._surf
            w, h = surf.get_size()
            surf = pygame.transform.smoothscale(surf, (int(w*SCALE_FACTOR), int(h*SCALE_FACTOR)))
            self.walk_frames.append(frame)
        self.speed = 10
        self.current_frame = 0
        self.animation_timer = 0.1
        self.time_since_last_frame = 0

    def update_animation(self, dt):
        self.time_since_last_frame += dt
        if keyboard.left or keyboard.right:
            if self.time_since_last_frame >= self.animation_timer:
                self.current_frame = (self.current_frame + 1) % len(self.walk_frames)
                self.image = self.walk_frames[self.current_frame]
                self.time_since_last_frame = 0
        else:
            self.image = IMG_HERO
            self.current_frame = 0

    def move(self, width, dt):
        self.update_animation(dt)
        if keyboard.left and self.left > 0:
            self.x -= self.speed
        if keyboard.right and self.right < width:
            self.x += self.speed

# Remover duplicatas e corrigir indentação das próximas classes antes de continuar


# --- MusicalNote deve ser classe de topo ---


class MusicalNote(Actor):
    def __init__(self, pos):
        self.animation_frames = IMG_NOTE
        self.current_frame = 0
        super().__init__(self.animation_frames[self.current_frame], pos)
        # Escala o sprite da nota
        w, h = self._surf.get_size()
        self._surf = pygame.transform.smoothscale(self._surf, (int(w*SCALE_FACTOR), int(h*SCALE_FACTOR)))
        self._orig_surf = self._surf
        self.speed = random.randint(3, 6)
        self.animation_timer = 0.15
        self.time_since_last_frame = 0

    def update_animation(self, dt):
        self.time_since_last_frame += dt
        if self.time_since_last_frame > self.animation_timer:
            self.current_frame = (self.current_frame + 1) % len(self.animation_frames)
            self.image = self.animation_frames[self.current_frame]
            self.time_since_last_frame = 0

    def update(self, dt):
        self.y += self.speed
        self.update_animation(dt)

# --- PhaseOne deve ser classe de topo ---
class PhaseOne:
    def __init__(self, width, height, on_complete_callback):
        self.width = width
        self.height = height
        self.on_complete = on_complete_callback
        self.reset()

    def reset(self):
        self.player = Player(pos=(self.width / 2, self.height - 50))
        self.notes = []
        self.score = 0
        self.time_to_next_note = 0
        self.game_over = False
        self.target_score = 10
        self.bg_index = 0

    def create_note(self):
        x = random.randint(50, self.width - 50)
        note = MusicalNote(pos=(x, -20))
        self.notes.append(note)

    def update(self, dt):
        if self.game_over: return
        self.player.move(self.width, dt)
        self.time_to_next_note -= dt
        if self.time_to_next_note <= 0:
            self.create_note()
            self.time_to_next_note = random.uniform(0.5, 1.5)
        for note in self.notes[:]:
            note.update(dt)
            if note.colliderect(self.player):
                self.score += 1
                self.notes.remove(note)
            elif note.top > self.height:
                self.notes.remove(note)
        if self.score < 4:
            self.bg_index = 0
        elif self.score < 8:
            self.bg_index = 1
        else:
            self.bg_index = 2
        if self.score >= self.target_score:
            self.game_over = True
            self.on_complete()

    def draw(self, screen):
        # Redimensiona o fundo para ocupar a tela inteira
        bg_img_path = f"images/{IMG_BG[self.bg_index]}"
        bg_img = pygame.image.load(bg_img_path)
        bg_img = pygame.transform.scale(bg_img, (screen.surface.get_width(), screen.surface.get_height()))
        screen.surface.blit(bg_img, (0, 0))
        self.player.draw()
        for note in self.notes:
            note.draw()
        screen.draw.text(f"Pontos: {self.score} / {self.target_score}", (20, 20), fontsize=36, color="white")

