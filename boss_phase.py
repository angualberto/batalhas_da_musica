
# --- IMPORTS PRIMEIRO ---
from pgzero.builtins import Actor, animate, keyboard, Rect, clock, sounds
import pygame
import random
import itertools

LIGHTNING_IMG = "villain/projectile_ray/lightningfallingfromthesky.png"

class Lightning(Actor):
    def __init__(self, pos):
        super().__init__(LIGHTNING_IMG, pos)
        self._surf = pygame.transform.scale(self._surf, (40, 80))
        self._orig_surf = self._surf
        self.speed = random.randint(10, 16)
        self._update_pos()

    def update(self):
        self.y += self.speed


# boss_phase.py
# Lógica da fase do chef final (COM CAMINHOS DE IMAGEM ATUALIZADOS).

from pgzero.builtins import Actor, animate, keyboard, Rect, clock, sounds
import pygame
import random
import itertools

# --- Caminhos globais ---
villain_frames = itertools.cycle([
    "villain/vilaomove1.png",
    "villain/vilaomove2.png"
])
IMG_VILLAIN = next(villain_frames)
IMG_BOMB = "villain/projectile_ray/pumpeffect1.png"
IMG_COUNTER = "hero/hero1.png"  # projétil do herói (usar heromove ou hero1)
IMG_EXPLOSION = [
    "villain/projectile_ray/pumpeffect1.png",
    "villain/projectile_ray/pumpeffect2.png",
    "villain/projectile_ray/pumpeffect3-removebg-preview.png"
]
IMG_BG = [
    "background/manha.png",
    "background/tarde.png",
    "background/noite.png"
]

# Sons
SOUND_BG = "background_music.mp3"
SOUND_BOMB = "boom-8-bit-36004.mp3"
SOUND_GAMEOVER = "videogame-death-sound-43894.mp3"
SOUND_SHOOT = "game-character-140506.mp3"  # som do herói disparando
SOUND_DRAMATIC = "dramatic-synth-echo-43970.mp3"



# --- Classes ---


class Boss(Actor):
    """ O maestro vilão animado. """
    def __init__(self, pos, **kwargs):
        super().__init__(IMG_VILLAIN, pos, **kwargs)
        # Reduzir para 50% do tamanho sugerido (120x70 -> 60x35)
        self._surf = pygame.transform.scale(self._surf, (60, 35))
        self._orig_surf = self._surf
        self._update_pos()
        # Posição: canto direito, embaixo, alinhado com o herói
        self.x = 1020 - 60 // 2 - 20  # 1020 largura tela, 60 largura boss, 20 margem
        self.y = 600 - 35 // 2 - 50   # 600 altura tela, 35 altura boss, 50 igual ao herói
        self.time_to_shoot = 2.0
        self.anim_timer = 0.0
        self.anim_interval = 0.25

    def update(self, dt, width):
        # Não se move, só anima
        self.time_to_shoot -= dt
        self.anim_timer += dt
        if self.anim_timer > self.anim_interval:
            self.image = next(villain_frames)
            self.anim_timer = 0.0
        return self.time_to_shoot <= 0

    def reset_shoot_timer(self):
        self.time_to_shoot = random.uniform(1.0, 2.5)



class Bomb(Actor):
    def __init__(self, pos, **kwargs):
        super().__init__(IMG_BOMB, pos, **kwargs)
        self._surf = pygame.transform.scale(self._surf, (50, 50))  # Escala sugerida
        self._orig_surf = self._surf
        self.speed_y = 8  # velocidade inicial aumentada
        self.gravity = 0.5  # gravidade aumentada
        self.hitbox_offset = 10  # Reduz hitbox para colisão mais justa

    def colliderect(self, other):
        # Hitbox reduzida
        return Rect((self.x + self.hitbox_offset, self.y + self.hitbox_offset),
                    (self.width - 2 * self.hitbox_offset, self.height - 2 * self.hitbox_offset)).colliderect(other._rect)

    def update(self):
        self.speed_y += self.gravity
        self.y += self.speed_y



class CounterProjectile(Actor):
    def __init__(self, pos):
        super().__init__(IMG_COUNTER, pos)
        self._surf = pygame.transform.scale(self._surf, (25, 25))  # Escala sugerida
        self._orig_surf = self._surf
        self.speed_y = -6

    def update(self):
        self.y += self.speed_y



class Explosion(Actor):
    def __init__(self, pos):
        self.animation_frames = IMG_EXPLOSION
        self.current_frame = 0
        super().__init__(self.animation_frames[self.current_frame], pos)
        self._surf = pygame.transform.scale(self._surf, (60, 60))  # Escala sugerida
        self._orig_surf = self._surf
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
        # Boss alinhado embaixo, à direita
        self.boss = Boss(pos=(self.width - 60 // 2 - 20, self.height - 35 // 2 - 50))
        self.bombs = []
        self.counters = []

        self.explosions = []
        self.lightnings = []
        self.time_to_next_lightning = 1.0
        self.game_over = False
        self.win = False
        self.bg_index = 0
        # Fibonacci para bombas (quantidade)
        self.fib_n1 = 3
        self.fib_n2 = 5
        self.fib_count = 0
        self.time_to_next_bomb = 0.5
        self.bombs_to_spawn = self.fib_n1
        # Apenas configura o som de fundo ao iniciar a fase
        try:
            if not pygame.mixer.music.get_busy():
                pygame.mixer.music.load(SOUND_BG)
                pygame.mixer.music.play(-1)
        except Exception:
            pass

    def update(self, dt):
        if self.game_over: return
        self.player.move(self.width, dt)

        # Gerar raios caindo do céu
        self.time_to_next_lightning -= dt
        if self.time_to_next_lightning <= 0:
            x = random.randint(60, self.width - 60)
            lightning = Lightning(pos=(x, -40))
            self.lightnings.append(lightning)
            self.time_to_next_lightning = random.uniform(1.0, 2.0)

        for lightning in self.lightnings[:]:
            lightning.update()
            if lightning.colliderect(self.player):
                self.game_over = True
                self.lightnings.remove(lightning)
                # Efeito animado de impacto do raio
                self.explosions.append(Explosion(self.player.pos))
                # Efeito extra: animação do raio usando pumpeffect
                for i, effect_img in enumerate(IMG_EXPLOSION):
                    effect = Actor(effect_img, self.player.pos)
                    effect._surf = pygame.transform.scale(effect._surf, (60, 60))
                    effect._orig_surf = effect._surf
                    self.explosions.append(effect)
                try:
                    sounds[SOUND_GAMEOVER].play()
                except Exception:
                    pass
                clock.schedule_unique(self.on_complete, 2.0)
            elif lightning.y > self.height:
                self.lightnings.remove(lightning)

        # Fibonacci para bombas (quantidade)
        self.time_to_next_bomb -= dt
        if self.time_to_next_bomb <= 0:
            for _ in range(self.bombs_to_spawn):
                bomb = Bomb(pos=(self.boss.x, self.boss.bottom))
                self.bombs.append(bomb)
                try: sounds[SOUND_BOMB].play()
                except Exception: pass
            next_fib = self.fib_n1 + self.fib_n2
            self.fib_n1, self.fib_n2 = self.fib_n2, next_fib
            self.bombs_to_spawn = next_fib
            self.time_to_next_bomb = 0.5
            self.fib_count += 1

        if keyboard.space:
            counter = CounterProjectile(pos=(self.player.x, self.player.top))
            self.counters.append(counter)
            try: sounds[SOUND_SHOOT].play()
            except Exception: pass

        for bomb in self.bombs[:]:
            bomb.update()
            if bomb.colliderect(self.player):
                self.game_over = True
                self.bombs.remove(bomb)
                self.explosions.append(Explosion(self.player.pos))
                try:
                    sounds[SOUND_GAMEOVER].play()
                except Exception:
                    pass
                clock.schedule_unique(self.on_complete, 2.0)
            for counter in self.counters[:]:
                if bomb.colliderect(counter):
                    self.bombs.remove(bomb)
                    self.counters.remove(counter)
                    self.explosions.append(Explosion(bomb.pos))
                    break
            if bomb.y > self.height:
                self.bombs.remove(bomb)
                self.explosions.append(Explosion(bomb.pos))

        for counter in self.counters[:]:
            counter.update()
            if counter.y < 0:
                self.counters.remove(counter)

        for explosion in self.explosions[:]:
            if isinstance(explosion, Explosion):
                explosion.update(dt)
                if explosion.is_finished:
                    self.explosions.remove(explosion)

    def draw(self, screen):
        screen.blit(IMG_BG[self.bg_index], (0, 0))
        self.player.draw()
        self.boss.draw()
        for lightning in self.lightnings:
            lightning.draw()
        for bomb in self.bombs:
            bomb.draw()
        for counter in self.counters:
            counter.draw()
        for explosion in self.explosions:
            explosion.draw()
        if self.game_over and not self.win:
            try: sounds[SOUND_DRAMATIC].play()
            except Exception: pass
            screen.draw.text("VOCÊ PERDEU!", center=(self.width / 2, self.height / 2), fontsize=80, color="red")
