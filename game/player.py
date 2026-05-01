import pygame
from .config import GameConfig


class Frog:
    def __init__(self, asset_manager):
        self.asset_manager = asset_manager
        self.reset_position()
        self.lives = GameConfig.INITIAL_LIVES
        self.score = 0
        self.direction = 'up'
        self.is_on_log = False
        self.current_log = None
        self.alive = True
        self.homes_filled = []
    
    def reset_position(self):
        self.x = GameConfig.FROG_START_X
        self.y = GameConfig.FROG_START_Y
        self.direction = 'up'
        self.is_on_log = False
        self.current_log = None
        self.alive = True
    
    def move(self, direction):
        if not self.alive:
            return
        
        old_x, old_y = self.x, self.y
        
        if direction == 'up':
            self.y -= GameConfig.FROG_SPEED
            self.direction = 'up'
        elif direction == 'down':
            self.y += GameConfig.FROG_SPEED
            self.direction = 'down'
        elif direction == 'left':
            self.x -= GameConfig.FROG_SPEED
            self.direction = 'left'
        elif direction == 'right':
            self.x += GameConfig.FROG_SPEED
            self.direction = 'right'
        
        if self.x < 0:
            self.x = 0
        if self.x > GameConfig.SCREEN_WIDTH - GameConfig.FROG_SIZE:
            self.x = GameConfig.SCREEN_WIDTH - GameConfig.FROG_SIZE
        if self.y < GameConfig.HOME_ROW * GameConfig.LANE_HEIGHT:
            self.y = GameConfig.HOME_ROW * GameConfig.LANE_HEIGHT
        if self.y > GameConfig.BOTTOM_GRASS_ROW_2 * GameConfig.LANE_HEIGHT:
            self.y = GameConfig.BOTTOM_GRASS_ROW_2 * GameConfig.LANE_HEIGHT
        
        if old_y > self.y:
            self.score += 10
    
    def move_with_log(self, log_speed_x):
        if self.is_on_log:
            self.x += log_speed_x
            
            if self.x < 0 or self.x > GameConfig.SCREEN_WIDTH - GameConfig.FROG_SIZE:
                self.die()
    
    def die(self):
        self.alive = False
        self.lives -= 1
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, GameConfig.FROG_SIZE, GameConfig.FROG_SIZE)
    
    def get_current_row(self):
        return int(self.y // GameConfig.LANE_HEIGHT)
    
    def is_in_road(self):
        row = self.get_current_row()
        return GameConfig.ROAD_START_ROW <= row <= GameConfig.ROAD_END_ROW
    
    def is_in_river(self):
        row = self.get_current_row()
        return GameConfig.RIVER_START_ROW <= row <= GameConfig.RIVER_END_ROW
    
    def is_in_safe_zone(self):
        row = self.get_current_row()
        safe_rows = [GameConfig.HOME_ROW, GameConfig.MIDDLE_GRASS_ROW, 
                     GameConfig.BOTTOM_GRASS_ROW_1, GameConfig.BOTTOM_GRASS_ROW_2]
        return row in safe_rows
    
    def check_home_collision(self):
        frog_rect = self.get_rect()
        
        for i, (home_x, home_y) in enumerate(GameConfig.HOME_POSITIONS):
            home_rect = pygame.Rect(home_x, home_y, GameConfig.HOME_SIZE, GameConfig.HOME_SIZE)
            
            if frog_rect.colliderect(home_rect):
                if i in self.homes_filled:
                    return False
                
                self.homes_filled.append(i)
                self.score += 100
                return True
        
        return False
    
    def check_all_homes_filled(self):
        return len(self.homes_filled) >= len(GameConfig.HOME_POSITIONS)
    
    def update(self):
        pass
    
    def draw(self, screen):
        if not self.alive:
            return
        
        sprite = self.asset_manager.get_frog_sprite(self.direction)
        screen.blit(sprite, (self.x, self.y))
