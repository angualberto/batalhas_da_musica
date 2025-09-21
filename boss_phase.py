# boss_phase.py
# Lógica da fase do chefe final (COM CAMINHOS DE IMAGEM ATUALIZADOS).

from pgzero.builtins import Actor, animate, keyboard, Rect, clock, sounds
import random


# --- Caminhos globais para imagens e sons ---
import itertools

villain_frames = itertools.cycle(["villain/villaninmove1", "villain/villaninmove2"])
IMG_VILLAIN = next(villain_frames)
IMG_BOMB = "villain/projectile_ray/pump.png"
IMG_EXPLOSION = [
    "villain/projectile_ray/pumpeffect1.png",
    "villain/projectile_ray/pumpeffect2.png",
    "villain/projectile_ray/pumpeffect3.png"
]
IMG_BG = [
    "background/manha",
    "background/tarde",
    "background/noite"
]
SOUND_BG = "background_music.mp3"
SOUND_BOMB = "boom-8-bit-36004.mp3"
SOUND_GAMEOVER = "videogame-death-sound-43894.mp3"

# --- Classes ---

class Boss(Actor):
    """ O maestro vilão animado. """
    def __init__(self, pos, **kwargs):
        super().__init__(IMG_VILLAIN, pos, **kwargs)
        self.direction = 1
        self.speed = 3
        self.time_to_shoot = 2.0
        self.anim_timer = 0.0
        self.anim_interval = 0.25  # segundos entre frames

    def update(self, dt, width):
        self.x += self.speed * self.direction
        if self.right > width or self.left < 0:
            self.direction *= -1
        self.time_to_shoot -= dt
        # Animação automática
        self.anim_timer += dt
        if self.anim_timer > self.anim_interval:
            self.image = next(villain_frames)
            self.anim_timer = 0.0
        return self.time_to_shoot <= 0

    def reset_shoot_timer(self):
        self.time_to_shoot = random.uniform(1.0, 2.5)

class Bomb(Actor):
    """ A bomba que o chefe atira. """
    def __init__(self, pos, **kwargs):
        super().__init__(IMG_BOMB, pos, **kwargs)
        self.speed_y = 0
        self.gravity = 0.3

    def update(self):
        self.speed_y += self.gravity
        self.y += self.speed_y

class Explosion(Actor):
    """ Controla a animação da explosão. """
    def __init__(self, pos):
        self.animation_frames = IMG_EXPLOSION
        self.current_frame = 0
        super().__init__(self.animation_frames[self.current_frame], pos)
        self.animation_timer = 0.1
        self.time_since_last_frame = 0
        self.is_finished = False

    def update(self, dt):
        if self.is_finished: return
        self.time_since_last_frame += dt
        if self.time_since_last_frame > self.animation_timer:
            self.current_frame += 1
            if self.current_frame >= len(self.animation_frames):
                self.is_finished = True
            else:
                self.image = self.animation_frames[self.current_frame]
                self.time_since_last_frame = 0

# --- Classe Principal da Fase ---

class BossPhase:
    """ Gerencia todos os elementos da Fase do Chefe. """
    def __init__(self, width, height, on_complete_callback):
        self.width = width
        self.height = height
        self.on_complete = on_complete_callback
        from phase_one import Player
        self.Player = Player
        self.reset()
        self.bg_index = 0

    def reset(self):
        self.player = self.Player(pos=(self.width / 2, self.height - 50))
        self.boss = Boss(pos=(self.width / 2, 80))
        self.bombs = []
        self.explosions = []
        self.game_over = False
        self.win = False
        self.bg_index = 0

    def update(self, dt):
        if self.game_over:
            return
        self.player.move(self.width, dt)

        # Bomba lançada (emoção: tensão)
        if self.boss.update(dt, self.width):
            self.boss.reset_shoot_timer()
            bomb = Bomb(pos=self.boss.pos)
            self.bombs.append(bomb)
            try:
                sounds["boom-8-bit-36004"].play()  # Som de bomba lançada
            except Exception:
                pass

        for bomb in self.bombs[:]:
            bomb.update()
            if bomb.colliderect(self.player):
                self.game_over = True
                self.bombs.remove(bomb)
                self.explosions.append(Explosion(self.player.pos))
                try:
                    sounds["videogame-death-sound-43894"].play()  # type: ignore # Som de derrota
                except Exception:
                    pass
                clock.schedule_unique(self.on_complete, 2.0)
            elif bomb.y > self.height - 40:
                self.bombs.remove(bomb)
                self.explosions.append(Explosion(bomb.pos))
                try:
                    sounds["game-over-transition-fx-178632"].play()  # Som de explosão/efeito
                except Exception:
                    pass

        for explosion in self.explosions[:]:
            explosion.update(dt)
            if explosion.is_finished:
                self.explosions.remove(explosion)

    def draw(self, screen):
        screen.blit(IMG_BG[self.bg_index], (0, 0))
        self.player.draw()
        self.boss.draw()
        for bomb in self.bombs:
            bomb.draw()
        for explosion in self.explosions:
            explosion.draw()
        if self.game_over and not self.win:
            try:
                sounds["dramatic-synth-echo-43970"].play()  # Som de emoção dramática na derrota
            except Exception:
                pass
            screen.draw.text("VOCÊ PERDEU!", center=(self.width / 2, self.height / 2), fontsize=80, color="red")
