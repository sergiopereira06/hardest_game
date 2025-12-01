from assets.settings import *


def final_game(game):
    font = pygame.font.SysFont('Arial', 50)
    string = 'FINISH GAME'
    width, height = font.size(string)   
    game.screen.blit(
        font.render(
            string,
            False,
            pygame.Color("white"),
        ), ((WIDTH//2)-(width//2), (HEIGHT//2)-(height//2)),
    )

class Wall(pygame.sprite.Sprite):
    def __init__(self, game, pos, surf):
        self.groups = game.all_sprites, game.walls
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = surf
        self.image = pygame.transform.scale(self.image, (self.image.get_size()[0] * SCALE, self.image.get_size()[1] * SCALE))
        self.rect = self.image.get_rect(topleft=pos)
        
class Background(pygame.sprite.Sprite):
    def __init__(self, game, pos, surf):
        self.groups = game.all_sprites, game.backgrounds
        pygame.sprite.Sprite.__init__(self, self.groups)
        self.game = game
        self.image = surf
        self.image = pygame.transform.scale(self.image, (self.image.get_size()[0] * SCALE, self.image.get_size()[1] * SCALE))
        self.rect = self.image.get_rect(topleft=pos)
        

class Final_Area:
    def __init__(self, game, rect) -> None:
        self.rect = pygame.Rect(*rect)
        self.game = game
        
class Checkpoint:
    def __init__(self, game, rect) -> None:
        self.rect = pygame.Rect(*rect)
        self.game = game
        self.checkable = False
    
    def draw(self):
        if not self.checkable:
            pygame.draw.circle(self.game.screen, 'black', self.rect.center, self.rect.width//2)
            pygame.draw.circle(self.game.screen, 'yellow', self.rect.center, (self.rect.width//2)-5)

class Player:
    def __init__(self, game, rect):
        self.game = game
        self.x = rect[0]
        self.y = rect[1]
        self.inicial_position = self.x, self.y
        self.speed = 150
        self.rect = pygame.Rect(*rect)
        
    def draw(self):
        pygame.draw.rect(self.game.screen, 'black', self.rect)
        pygame.draw.rect(self.game.screen, 'red', (self.rect.x+6, self.rect.y+6, self.rect.w-12, self.rect.h-12))
        
    def update(self):
        self.get_keys()
        self.collision_final_area_inside()
        self.collision_balls()
        self.collision_checkpoint()
        self.x += self.vx * self.game.dt
        self.y += self.vy * self.game.dt
        self.rect.x = min(max(self.x, 0), WIDTH - self.rect.width)
        self.collision_with_walls('x')
        self.rect.y = min(max(self.y, 0), HEIGHT - self.rect.height)
        self.collision_with_walls('y')
        
    
    def collision_with_walls(self, dir):
        hits = pygame.sprite.spritecollide(self, self.game.walls, False)
        if dir == 'x':
            if hits:
                if self.vx > 0:
                    self.x = hits[0].rect.left - self.rect.width
                if self.vx < 0:
                    self.x = hits[0].rect.right
                self.vx = 0
                self.rect.x = self.x
        if dir == 'y':
            if hits:
                if self.vy > 0:
                    self.y = hits[0].rect.top - self.rect.height
                if self.vy < 0:
                    self.y = hits[0].rect.bottom
                self.vy = 0
                self.rect.y = self.y
    
    def collision_final_area_inside(self):
        if(self.rect.right <= self.game.final_area.rect.right and
            self.rect.left >= self.game.final_area.rect.left and
            self.rect.top >= self.game.final_area.rect.top and
            self.rect.bottom <= self.game.final_area.rect.bottom):
            if len(self.game.checkpoints) > 0:
                b = True
                for checkpoint in self.game.checkpoints:
                    if not checkpoint.checkable:
                        b = False
                        break
                if b:
                    self.game.scene += 1
                    self.game.all_sprites.empty()
                    self.game.backgrounds.empty()
                    self.game.walls.empty()
                    self.game.load_data()
            else:
                self.game.scene += 1
                self.game.all_sprites.empty()
                self.game.backgrounds.empty()
                self.game.walls.empty()
                self.game.load_data()
    
    def collision_balls(self):
        for circle in self.game.circles:
            if self.rect.colliderect(circle.rect):
                self.x, self.y = self.inicial_position
                self.rect.topleft = self.x, self.y
                self.game.deaths += 1
                for cp in self.game.checkpoints:
                    cp.checkable = False
                
    def collision_checkpoint(self):
        for checkpoint in self.game.checkpoints:
            if self.rect.colliderect(checkpoint.rect):
                checkpoint.checkable = True
        
    def get_keys(self):
        self.vx, self.vy = 0, 0
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.vx = -self.speed
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.vx = self.speed
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            self.vy = -self.speed
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            self.vy = self.speed
        if self.vx != 0 and self.vy != 0:
            self.vx *= 0.7071
            self.vy *= 0.7071
