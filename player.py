import pygame
from circleshape import CircleShape
from constants import *
from shot import *



class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.cooldown_timer = 0            
        
    def update(self,dt):
        self.cooldown_timer -= dt
        keys = pygame.key.get_pressed()

        # A key: rotate left (negative speed)
        if keys[pygame.K_a]:
            self.rotate(-dt)
            
        # D key: rotate right (positive speed)
        if keys[pygame.K_d]:
            self.rotate(dt)
        
        # W key: to move forward(positive speed)
        if keys[pygame.K_w]:
            self.move(dt)
            
        # S key: to move backward(negative speed)
        if keys[pygame.K_s]:
            self.move(-dt)
                
        if keys[pygame.K_SPACE]:
            self.shoot()
      
     # rotate the player
    def rotate(self, dt):
        # Adds speed * dt to current rotation
        self.rotation += PLAYER_TURN_SPEED * dt
        
    def move(self, dt):
        # create a vector pointing down
        unit_vector = pygame.Vector2(0,1)
        # rotate by players current rotation
        rotated_vector = unit_vector.rotate(self.rotation)
        # length the player should move during frame
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        # add vector to player position to move 
        self.position += rotated_with_speed_vector
        
    #shoot method
    def shoot(self):
        if self.cooldown_timer > 0:
            return
        velocity = pygame.Vector2(0, 1).rotate(self.rotation) *  PLAYER_SHOOT_SPEED
        shot = Shot(self.position.x, self.position.y)
        shot.velocity = velocity
        self.cooldown_timer = PLAYER_SHOOT_COOLDOWN_SECONDS
       
        
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    # override draw method of CircleShape to draw player
    def draw(self, screen):
        pygame.draw.polygon(screen, "white", self.triangle(), LINE_WIDTH)
    
