import pygame

# Base class fpr game objects
class CircleShape(pygame.sprite.Sprite):
    def __init__(self, x, y, radius):
        #we will be using this later
        if hasattr(self, "containers"):
            super().__init__(self.containers)
        else:
            super().__init__()

        self.position = pygame.Vector2(x, y)
        self.velocity = pygame.Vector2(0, 0)
        self.radius = radius
    
    def draw(self, screen):
        # handled in child classes
        pass

    def update(self, dt):
        # handled in child classes
        pass

    def collides_with(self, other):
        distance = self.position.distance_to(other.position)
        collision_distance = self.radius + other.radius
        if distance <= collision_distance:
            return True
        return False