from assets.settings import *
from assets.map import Map
from assets.sprites import *

class Game:
    def __init__(self):
        pygame.init()
        self.inicial_cheat = 0
        self.screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption('Hardest Game')
        self.clock = pygame.time.Clock()
        self.all_sprites = pygame.sprite.Group()
        self.walls = pygame.sprite.Group()
        self.backgrounds = pygame.sprite.Group()
        self.deaths = 0
        self.scene = 1
        self.final_game = False
        self.load_data()
        
    def load_data(self):
        self.circles = []
        self.checkpoints = []
        self.final_area = None
        self.player = None
        if self.scene <= 30:
            self.map = Map(f'scene_{self.scene}.tmx', self)
        else:
            self.final_game = True
        
    def run(self):
        while True:
            self.timer = pygame.time.get_ticks()
            sec = (self.timer//1000)%60
            minu = (self.timer//60000)%60
            sec = f'0{sec}' if sec < 10 else sec
            minu = f'0{minu}' if minu < 10 else minu
            pygame.display.set_caption(f'time: {minu}:{sec} - deaths: {self.deaths}')
            
            self.dt = self.clock.tick(FPS)/1000
            self.events()
            self.update()
            self.draw()
    
    def quit(self):
        pygame.quit()
        sys.exit()
    
    def update(self):
        self.all_sprites.update()  
        if self.player != None: self.player.update()
        [c.update() for c in self.circles]
        
    def draw(self):
        self.screen.fill('black')
        self.all_sprites.draw(self.screen)
        if self.player != None: self.player.draw()
        [c.draw() for c in self.checkpoints]
        [c.draw() for c in self.circles]
        if self.final_game:
            final_game(self)
            
        pygame.display.flip()
    
    def events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
        key = pygame.key.get_pressed()
        if key[pygame.K_ESCAPE]:
            self.quit()
        if key[pygame.K_RETURN]:
            self.inicial_cheat = pygame.time.get_ticks()
        if key[pygame.K_n] and key[pygame.K_x] and key[pygame.K_t]:
            if pygame.time.get_ticks() - self.inicial_cheat < 2000:
                self.inicial_cheat = 0
                self.scene += 1
                self.all_sprites.empty()
                self.backgrounds.empty()
                self.walls.empty()
                self.load_data()
    
g = Game()
g.run()