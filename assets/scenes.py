from assets.settings import *

class Circles:
    def __init__(self, game, rect, tp, config) -> None:
        self.game = game
        self.pause = False
        self.rect = pygame.Rect(*rect)
        self.x , self.y = math.floor(rect[0]), math.floor(rect[1])
        self.tp = tp
        self.config = config
        if self.tp in 'NRL': self.setup_lim_move()
        if self.tp == 'T': self.setup_tranlation()
        
    def setup_lim_move(self):
        self.speed = self.config['speed']
        self.vx, self.vy = self.config['vx'], self.config['vy']
        self.min_x, self.min_y = math.floor(self.config['min_x']*SCALE), math.floor(self.config['min_y']*SCALE)
        self.max_x, self.max_y = math.floor(self.config['max_x']*SCALE), math.floor(self.config['max_y']*SCALE)
        self.max_x = self.max_x if self.max_x > 0 else WIDTH
        self.max_y = self.max_y if self.max_y > 0 else HEIGHT
        
    def setup_tranlation(self):
        self.center_x, self.center_y= math.floor(self.config['center_x']*SCALE)-1, math.floor(self.config['center_y']*SCALE)-1
        self.angular_speed = self.config['speed']
        self.angle = math.atan2(self.center_y - self.rect.centery, self.center_x - self.rect.centerx)
        self.radius = math.sqrt((self.center_x - self.rect.centerx)**2 + (self.center_y - self.rect.centery)**2)
        self.inicial_angle  = self.angle
        self.timer_on, self.timer_off = 0, 0
    
    def collision_with_normal_move(self):
        if self.rect.x < self.min_x:
            self.vx = 1
        if self.rect.x > self.max_x:
            self.vx = -1
        if self.rect.y < self.min_y:
            self.vy = 1
        if self.rect.y > self.max_y:
            self.vy = -1
            
    def collision_with_rotation_move(self):
        if self.config['clockwise']:
            if self.rect.x >= self.max_x and self.rect.y == self.min_y:
                self.x = self.max_x
                self.vx, self.vy = 0, 1
            if self.rect.y >= self.max_y and self.rect.x == self.max_x:
                self.y = self.max_y
                self.vx, self.vy = -1, 0
            if self.rect.x <= self.min_x and self.rect.y == self.max_y:
                self.x = self.min_x
                self.vx, self.vy = 0, -1
            if self.rect.y <= self.min_y and self.rect.x == self.min_x:
                self.y = self.min_y
                self.vx, self.vy = 1, 0
        else:
            if self.rect.x <= self.min_x and self.y == self.min_y:
                self.x = self.min_x
                self.vx, self.vy = 0, 1
            if self.rect.y <= self.min_y and self.x == self.max_x:
                self.y = self.min_y
                self.vx, self.vy = -1, 0
            if self.rect.x >= self.max_x and self.y == self.max_y:
                self.x = self.max_x
                self.vx, self.vy = 0, -1
            if self.rect.y >= self.max_y and self.x == self.min_x:
                self.y = self.max_y
                self.vx, self.vy = 1, 0
    
    def collision_with_L_move(self):
        if self.config['direction'] == 1:
            if self.rect.y < self.min_y and self.rect.x == self.max_x:
                self.y = self.min_y
                self.vx, self.vy = 0, 1
            if self.rect.y > self.max_y and self.rect.x == self.max_x:
                self.y = self.max_y
                self.vx, self.vy = -1, 0
            if self.rect.x < self.min_x and self.rect.y == self.max_y:
                self.x = self.min_x
                self.vx, self.vy = 1, 0
            if self.rect.x > self.max_x and self.rect.y == self.max_y:
                self.x = self.max_x
                self.vx, self.vy = 0, -1
        if self.config['direction'] == 2:
            if self.rect.y < self.min_y and self.rect.x == self.max_x:
                self.y = self.min_y
                self.vx, self.vy = -1, 0
            if self.rect.y > self.max_y and self.rect.x == self.max_x:
                self.y = self.max_y
                self.vx, self.vy = 0, -1
            if self.rect.x < self.min_x and self.rect.y == self.min_y:
                self.x = self.min_x
                self.vx, self.vy = 1, 0
            if self.rect.x > self.max_x and self.rect.y == self.min_y:
                self.x = self.max_x
                self.vx, self.vy = 0, 1       
            
    def draw(self):
        pygame.draw.circle(self.game.screen, 'black', self.rect.center, self.rect.width//2)
        pygame.draw.circle(self.game.screen, 'blue', self.rect.center, (self.rect.width//2)-5)
        
    def update(self):
        if not self.pause:
            if self.tp in 'NRL':
                if self.tp == 'N': self.collision_with_normal_move()
                if self.tp == 'R': self.collision_with_rotation_move()
                if self.tp == 'L': self.collision_with_L_move()
                self.x += self.vx * self.speed * self.game.dt
                self.y += self.vy * self.speed * self.game.dt
                self.rect.topleft = self.x, self.y
            if self.tp == 'T':
                self.angle = (self.angle + self.angular_speed) % (2 * math.pi)
                self.x = self.center_x + int(math.cos(self.angle) * self.radius)
                self.y = self.center_y + int(math.sin(self.angle) * self.radius)
                self.rect.center = self.x, self.y
                tol = 0.01
                if self.config['reverse']:
                    if (math.isclose(self.angle % (math.pi*2), (self.inicial_angle) % (math.pi*2), abs_tol=tol)) and pygame.time.get_ticks() - self.timer_on >= 500:
                        self.angular_speed *= -1
                        self.timer_on = pygame.time.get_ticks()
                if self.config['timer']:
                    if (math.isclose(self.angle % (math.pi*2), (self.inicial_angle + (2*math.pi)) % (math.pi*2), abs_tol=tol) or 
                        math.isclose(self.angle % (math.pi*2), (self.inicial_angle + (math.pi / 2)) % (math.pi*2), abs_tol=tol) or 
                        math.isclose(self.angle % (math.pi*2), (self.inicial_angle + (math.pi)) % (math.pi*2), abs_tol=tol) or
                        math.isclose(self.angle % (math.pi*2), (self.inicial_angle + (3 * math.pi / 2)) % (math.pi*2), abs_tol=tol)) and pygame.time.get_ticks() - self.timer_off >= 500:
                        self.pause = True
                        self.timer_on = pygame.time.get_ticks()
        else:
            if pygame.time.get_ticks() - self.timer_on >= self.config['time']*1000:
                self.pause = False
                self.timer_off = pygame.time.get_ticks()