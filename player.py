import pygame
from constants import *
from circleshape import CircleShape
from shot import Shot

class Player(CircleShape):
    containers = ()

    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.shoot_cooldown_timer = 0

    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]       

    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)

    def move(self, dt):
        unit_vector = pygame.Vector2(0,1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        #if self.shoot_cooldown_timer != 0: 
        #    if self.shoot_cooldown_timer >= dt:
        #        self.shoot_cooldown_timer -= dt
        #    else:
        #        self.shoot_cooldown_timer = 0

        if self.shoot_cooldown_timer > 0:
            self.shoot_cooldown_timer -= dt
#
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
            self.rotate(dt*-1)
        if keys[pygame.K_d]:
            self.rotate(dt)
        if keys[pygame.K_w]:
            self.move(dt)
        if keys[pygame.K_s]:
            self.move(dt*-1)
        if keys[pygame.K_SPACE]:
            if self.shoot_cooldown_timer > 0:
                pass
            else:
                self.shoot()
                self.shoot_cooldown_timer = PLAYER_SHOOT_COOLDOWN_TIMER_SECONDS

    def shoot(self):
        shot = Shot(self.position.x, self.position.y, SHOT_RADIUS)
        unit_vector = pygame.Vector2(0, 1)
        rotated_unit_vector = unit_vector.rotate(self.rotation)
        rotated_velocity_vector = rotated_unit_vector * PLAYER_SHOT_SPEED
        shot.velocity = rotated_velocity_vector