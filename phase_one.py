"""
Sons disponíveis (use estes nomes nos trechos de sound.play() ou similares):
 8bit-music-for-game-68698.mp3
 background_music.mp3
 boom-8-bit-36004.mp3
 chill-drum-loop-6887.mp3
 collect-points-190037.mp3
 dramatic-synth-echo-43970.mp3
 game-character-140506.mp3
 game-over-transition-fx-178632.mp3
 game-start-317318.mp3
 sound_effect.wav
 videogame-death-sound-43894.mp3
"""
def scale_actor(actor, scale):
    w, h = actor._surf.get_size()
    new_size = (int(w * scale), int(h * scale))
    actor._surf = pygame.transform.smoothscale(actor._surf, new_size)
    actor._orig_surf = actor._surf
    return actor
# Primeira fase: guitarrista
# TODO: Implementar lógica da primeira fase


from pgzero.builtins import Actor, keyboard
import pygame
import random

# --- Escala global ---
SCALE_FACTOR = 0.35  # ajuste único para herói, notas, vilão

# --- Caminhos globais para imagens (sem duplo ponto e sem .png) ---
IMG_HERO = "hero/hero1"
IMG_HERO_WALK = [
    "hero/heromove1.png",
    "hero/heromove2.png",
    "hero/heromove3.png"
]
IMG_NOTE = [
    "notes/notefallingfromthesky.png"
]
IMG_NOTE_EFFECTS = [
    "notes/noteeffect1.png",
    "notes/noteeffect2.png",
    "notes/noteeffect3.png"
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
        scale_actor(self, SCALE_FACTOR)
        # Escala os frames de caminhada
        self.walk_frames = []
        for frame in IMG_HERO_WALK:
            frame_actor = Actor(frame, self.pos)
            scale_actor(frame_actor, SCALE_FACTOR)
            self.walk_frames.append(frame_actor.image)
        self.speed = 20  # Velocidade aumentada para atravessar a tela em ~1 segundo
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




# --- MusicalNote deve ser classe de topo ---


class MusicalNote(Actor):
    def __init__(self, pos):
        if not IMG_NOTE:
            raise ValueError("A lista IMG_NOTE está vazia! Adicione pelo menos uma imagem de nota.")
        super().__init__(IMG_NOTE[0], pos)
        # Redimensiona para 80x60
        self._surf = pygame.transform.scale(self._surf, (80, 60))
        self._update_pos()
        self.speed = random.randint(8, 12)  # velocidade aumentada

    def update(self, dt):
        self.y += self.speed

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
        self.effect_timer = 0
        self.effect_pos = None
        self.effect_frame = 0
        # Fibonacci para notas (quantidade)
        self.fib_n1 = 3
        self.fib_n2 = 5
        self.fib_count = 0
        self.time_to_next_note = 0.5
        self.notes_to_spawn = self.fib_n1

    def create_notes(self, n):
        for _ in range(n):
            x = random.randint(50, self.width - 50)
            note = MusicalNote(pos=(x, -20))
            self.notes.append(note)

    def update(self, dt):
        if self.game_over: return
        self.player.move(self.width, dt)
        # Atualiza efeito visual
        if self.effect_timer > 0:
            self.effect_timer -= dt
            if self.effect_timer <= 0:
                self.effect_pos = None
        # Só cria novas notas se não houver nenhuma
        if len(self.notes) == 0:
            self.time_to_next_note -= dt
            if self.time_to_next_note <= 0:
                self.create_notes(self.notes_to_spawn)
                # Fibonacci: próximo lote = soma dos dois anteriores
                next_fib = self.fib_n1 + self.fib_n2
                self.fib_n1, self.fib_n2 = self.fib_n2, next_fib
                self.notes_to_spawn = next_fib
                self.time_to_next_note = 0.5
                self.fib_count += 1
        for note in self.notes[:]:
            note.update(dt)
            if note.colliderect(self.player):
                self.score += 1
                self.effect_pos = (note.x, note.y)
                self.effect_timer = 0.4
                self.effect_frame = 0
                self.notes.remove(note)
            elif note.top > self.height:
                self.notes.remove(note)
                self.time_to_next_note = 0.5  # Pequeno delay para próxima nota
        # Atualiza frame do efeito
        if self.effect_timer > 0:
            self.effect_frame = int((0.4 - self.effect_timer) // (0.4/3)) % 3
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
        # Efeito visual ao pegar nota
        if self.effect_pos:
            effect_img = pygame.image.load(f"images/{IMG_NOTE_EFFECTS[self.effect_frame]}")
            effect_img = pygame.transform.scale(effect_img, (80, 60))
            screen.surface.blit(effect_img, (self.effect_pos[0]-40, self.effect_pos[1]-30))
        screen.draw.text(f"Pontos: {self.score} / {self.target_score}", (20, 20), fontsize=36, color="white")

