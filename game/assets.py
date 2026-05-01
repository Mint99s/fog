import pygame
import random
from .config import GameConfig


class AssetManager:
    def __init__(self):
        self.frog_sprites = {}
        self.vehicle_sprites = {}
        self.log_sprites = {}
        self.crocodile_sprite = None
        self.home_sprite = None
        self.grass_texture = None
        self.road_texture = None
        self.water_texture = None
    
    def create_frog_sprite(self, direction='up'):
        size = GameConfig.FROG_SIZE
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        body_color = GameConfig.COLORS['frog']
        dark_color = GameConfig.COLORS['frog_dark']
        
        pygame.draw.ellipse(surface, body_color, (2, 8, size - 4, size - 12))
        pygame.draw.ellipse(surface, dark_color, (2, 8, size - 4, size - 12), 2)
        
        head_offset = 4
        if direction == 'up':
            pygame.draw.ellipse(surface, body_color, (4, head_offset, size - 8, 16))
            pygame.draw.circle(surface, (255, 255, 255), (10, head_offset + 4), 5)
            pygame.draw.circle(surface, (255, 255, 255), (size - 10, head_offset + 4), 5)
            pygame.draw.circle(surface, (0, 0, 0), (10, head_offset + 4), 2)
            pygame.draw.circle(surface, (0, 0, 0), (size - 10, head_offset + 4), 2)
        elif direction == 'down':
            pygame.draw.ellipse(surface, body_color, (4, size - 20, size - 8, 16))
            pygame.draw.circle(surface, (255, 255, 255), (10, size - 10 - head_offset), 5)
            pygame.draw.circle(surface, (255, 255, 255), (size - 10, size - 10 - head_offset), 5)
            pygame.draw.circle(surface, (0, 0, 0), (10, size - 10 - head_offset), 2)
            pygame.draw.circle(surface, (0, 0, 0), (size - 10, size - 10 - head_offset), 2)
        elif direction == 'left':
            pygame.draw.ellipse(surface, body_color, (head_offset, 4, 16, size - 8))
            pygame.draw.circle(surface, (255, 255, 255), (head_offset + 4, 10), 5)
            pygame.draw.circle(surface, (255, 255, 255), (head_offset + 4, size - 10), 5)
            pygame.draw.circle(surface, (0, 0, 0), (head_offset + 4, 10), 2)
            pygame.draw.circle(surface, (0, 0, 0), (head_offset + 4, size - 10), 2)
        elif direction == 'right':
            pygame.draw.ellipse(surface, body_color, (size - 20 - head_offset, 4, 16, size - 8))
            pygame.draw.circle(surface, (255, 255, 255), (size - head_offset - 8, 10), 5)
            pygame.draw.circle(surface, (255, 255, 255), (size - head_offset - 8, size - 10), 5)
            pygame.draw.circle(surface, (0, 0, 0), (size - head_offset - 8, 10), 2)
            pygame.draw.circle(surface, (0, 0, 0), (size - head_offset - 8, size - 10), 2)
        
        leg_color = dark_color
        if direction == 'up':
            pygame.draw.ellipse(surface, leg_color, (0, 20, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (size - 8, 20, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (0, size - 8, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (size - 8, size - 8, 8, 6))
        elif direction == 'down':
            pygame.draw.ellipse(surface, leg_color, (0, 12, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (size - 8, 12, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (0, 4, 8, 6))
            pygame.draw.ellipse(surface, leg_color, (size - 8, 4, 8, 6))
        elif direction == 'left':
            pygame.draw.ellipse(surface, leg_color, (20, 0, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (20, size - 8, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (size - 8, 0, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (size - 8, size - 8, 6, 8))
        elif direction == 'right':
            pygame.draw.ellipse(surface, leg_color, (12, 0, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (12, size - 8, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (0, 0, 6, 8))
            pygame.draw.ellipse(surface, leg_color, (0, size - 8, 6, 8))
        
        return surface
    
    def create_vehicle_sprite(self, vehicle_type):
        if vehicle_type == 'car':
            width, height = 80, 36
            color = (200, 50, 50)
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, color, (4, 8, width - 8, height - 12), border_radius=4)
            pygame.draw.rect(surface, color, (20, 4, width - 40, 12), border_radius=2)
            
            pygame.draw.circle(surface, (30, 30, 30), (16, height - 4), 6)
            pygame.draw.circle(surface, (30, 30, 30), (width - 16, height - 4), 6)
            pygame.draw.circle(surface, (80, 80, 80), (16, height - 4), 3)
            pygame.draw.circle(surface, (80, 80, 80), (width - 16, height - 4), 3)
            
            pygame.draw.rect(surface, (100, 200, 255), (24, 6, 12, 8))
            pygame.draw.rect(surface, (100, 200, 255), (width - 36, 6, 12, 8))
            
            pygame.draw.rect(surface, (255, 200, 50), (2, 12, 4, 8))
            pygame.draw.rect(surface, (255, 100, 100), (width - 6, 12, 4, 8))
            
        elif vehicle_type == 'truck':
            width, height = 120, 36
            color = (50, 50, 200)
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, color, (4, 8, width - 8, height - 12), border_radius=2)
            pygame.draw.rect(surface, color, (4, 4, 36, height - 8), border_radius=2)
            
            pygame.draw.rect(surface, (180, 180, 180), (44, 8, width - 52, height - 14), border_radius=1)
            
            pygame.draw.circle(surface, (30, 30, 30), (20, height - 4), 6)
            pygame.draw.circle(surface, (30, 30, 30), (80, height - 4), 6)
            pygame.draw.circle(surface, (30, 30, 30), (width - 20, height - 4), 6)
            pygame.draw.circle(surface, (80, 80, 80), (20, height - 4), 3)
            pygame.draw.circle(surface, (80, 80, 80), (80, height - 4), 3)
            pygame.draw.circle(surface, (80, 80, 80), (width - 20, height - 4), 3)
            
            pygame.draw.rect(surface, (100, 200, 255), (12, 6, 10, 8))
            
            pygame.draw.rect(surface, (255, 200, 50), (2, 12, 4, 8))
            pygame.draw.rect(surface, (255, 100, 100), (width - 6, 12, 4, 8))
            
        elif vehicle_type == 'racecar':
            width, height = 60, 36
            color = (200, 200, 50)
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            
            pygame.draw.rect(surface, color, (4, 10, width - 8, height - 14), border_radius=6)
            pygame.draw.rect(surface, color, (16, 6, width - 32, 10), border_radius=4)
            
            pygame.draw.rect(surface, (180, 180, 180), (20, 8, width - 40, 6), border_radius=2)
            
            pygame.draw.circle(surface, (30, 30, 30), (14, height - 4), 5)
            pygame.draw.circle(surface, (30, 30, 30), (width - 14, height - 4), 5)
            pygame.draw.circle(surface, (80, 80, 80), (14, height - 4), 2)
            pygame.draw.circle(surface, (80, 80, 80), (width - 14, height - 4), 2)
            
            pygame.draw.rect(surface, (255, 100, 100), (width - 6, 12, 4, 8))
            pygame.draw.rect(surface, (255, 200, 50), (2, 12, 4, 8))
        
        else:
            width, height = 80, 36
            color = (200, 50, 50)
            surface = pygame.Surface((width, height), pygame.SRCALPHA)
            pygame.draw.rect(surface, color, (0, 0, width, height))
        
        return surface
    
    def create_log_sprite(self, log_type):
        if log_type == 'short_log':
            width = 120
        elif log_type == 'medium_log':
            width = 200
        else:
            width = 280
        
        height = 36
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        log_color = GameConfig.COLORS['log']
        dark_color = GameConfig.COLORS['log_dark']
        
        pygame.draw.ellipse(surface, log_color, (0, 2, width, height - 4))
        pygame.draw.ellipse(surface, dark_color, (0, 2, width, height - 4), 3)
        
        for i in range(3):
            offset = (width // 4) * (i + 1)
            pygame.draw.line(surface, dark_color, (offset, 4), (offset, height - 4), 2)
        
        pygame.draw.ellipse(surface, (160, 120, 80), (4, 6, 12, height - 12))
        pygame.draw.ellipse(surface, (160, 120, 80), (width - 16, 6, 12, height - 12))
        
        pygame.draw.circle(surface, (120, 80, 50), (10, height // 2), 4, 1)
        pygame.draw.circle(surface, (120, 80, 50), (width - 10, height // 2), 4, 1)
        
        return surface
    
    def create_crocodile_sprite(self):
        width = GameConfig.CROCODILE_WIDTH
        height = 36
        surface = pygame.Surface((width, height), pygame.SRCALPHA)
        
        croc_color = GameConfig.COLORS['crocodile']
        dark_color = GameConfig.COLORS['crocodile_dark']
        
        pygame.draw.ellipse(surface, croc_color, (20, 8, width - 50, height - 16))
        pygame.draw.ellipse(surface, dark_color, (20, 8, width - 50, height - 16), 2)
        
        pygame.draw.ellipse(surface, croc_color, (width - 40, 6, 30, height - 12))
        pygame.draw.ellipse(surface, dark_color, (width - 40, 6, 30, height - 12), 2)
        
        pygame.draw.circle(surface, (255, 255, 200), (width - 22, 12), 4)
        pygame.draw.circle(surface, (0, 0, 0), (width - 22, 12), 2)
        pygame.draw.circle(surface, (255, 255, 200), (width - 22, height - 12), 4)
        pygame.draw.circle(surface, (0, 0, 0), (width - 22, height - 12), 2)
        
        pygame.draw.ellipse(surface, croc_color, (4, 10, 20, height - 20))
        pygame.draw.ellipse(surface, dark_color, (4, 10, 20, height - 20), 2)
        
        for i in range(5):
            offset = 30 + i * 24
            pygame.draw.rect(surface, dark_color, (offset, 10, 12, height - 20), border_radius=2)
        
        pygame.draw.ellipse(surface, croc_color, (25, 2, 12, 8))
        pygame.draw.ellipse(surface, croc_color, (25, height - 10, 12, 8))
        pygame.draw.ellipse(surface, croc_color, (width - 65, 2, 12, 8))
        pygame.draw.ellipse(surface, croc_color, (width - 65, height - 10, 12, 8))
        
        return surface
    
    def create_home_sprite(self):
        size = GameConfig.HOME_SIZE
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, GameConfig.COLORS['grass'], (0, 0, size, size))
        
        pygame.draw.ellipse(surface, (0, 80, 0), (10, 10, size - 20, size - 20))
        
        return surface
    
    def create_filled_home_sprite(self):
        size = GameConfig.HOME_SIZE
        surface = pygame.Surface((size, size), pygame.SRCALPHA)
        
        pygame.draw.rect(surface, GameConfig.COLORS['grass'], (0, 0, size, size))
        pygame.draw.ellipse(surface, (0, 80, 0), (10, 10, size - 20, size - 20))
        
        frog_color = GameConfig.COLORS['frog']
        pygame.draw.ellipse(surface, frog_color, (size//2 - 12, size//2 - 10, 24, 20))
        pygame.draw.ellipse(surface, frog_color, (size//2 - 10, size//2 - 18, 20, 14))
        pygame.draw.circle(surface, (255, 255, 255), (size//2 - 5, size//2 - 14), 3)
        pygame.draw.circle(surface, (255, 255, 255), (size//2 + 5, size//2 - 14), 3)
        pygame.draw.circle(surface, (0, 0, 0), (size//2 - 5, size//2 - 14), 1)
        pygame.draw.circle(surface, (0, 0, 0), (size//2 + 5, size//2 - 14), 1)
        
        return surface
    
    def create_grass_texture(self):
        width = GameConfig.GRID_SIZE
        height = GameConfig.LANE_HEIGHT
        surface = pygame.Surface((width, height))
        
        surface.fill(GameConfig.COLORS['grass'])
        
        for _ in range(8):
            x = random.randint(0, width - 1)
            y = random.randint(0, height - 1)
            pygame.draw.circle(surface, (50, 160, 50), (x, y), 1)
        
        return surface
    
    def create_road_texture(self):
        width = GameConfig.SCREEN_WIDTH
        height = GameConfig.LANE_HEIGHT
        surface = pygame.Surface((width, height))
        
        surface.fill(GameConfig.COLORS['road'])
        
        for x in range(0, width, 80):
            pygame.draw.rect(surface, GameConfig.COLORS['road_line'], (x + 10, height//2 - 1, 30, 2))
        
        return surface
    
    def create_water_texture(self):
        width = GameConfig.SCREEN_WIDTH
        height = GameConfig.LANE_HEIGHT
        surface = pygame.Surface((width, height))
        
        surface.fill(GameConfig.COLORS['water'])
        
        for y in range(4, height, 12):
            for x in range(0, width, 40):
                offset = (y // 12) * 20
                pygame.draw.ellipse(surface, (0, 150, 220), (x + offset, y, 20, 4), 1)
        
        return surface
    
    def generate_all_assets(self):
        directions = ['up', 'down', 'left', 'right']
        for direction in directions:
            self.frog_sprites[direction] = self.create_frog_sprite(direction)
        
        for vehicle_info in GameConfig.VEHICLE_TYPES:
            vehicle_type = vehicle_info['name']
            self.vehicle_sprites[vehicle_type] = self.create_vehicle_sprite(vehicle_type)
        
        for log_info in GameConfig.LOG_TYPES:
            log_type = log_info['name']
            self.log_sprites[log_type] = self.create_log_sprite(log_type)
        
        self.crocodile_sprite = self.create_crocodile_sprite()
        self.home_sprite = self.create_home_sprite()
        self.filled_home_sprite = self.create_filled_home_sprite()
        
        self.grass_texture = self.create_grass_texture()
        self.road_texture = self.create_road_texture()
        self.water_texture = self.create_water_texture()
    
    def get_frog_sprite(self, direction='up'):
        return self.frog_sprites.get(direction, self.frog_sprites['up'])
    
    def get_vehicle_sprite(self, vehicle_type):
        return self.vehicle_sprites.get(vehicle_type, list(self.vehicle_sprites.values())[0])
    
    def get_log_sprite(self, log_type):
        return self.log_sprites.get(log_type, list(self.log_sprites.values())[0])
    
    def get_crocodile_sprite(self):
        return self.crocodile_sprite
    
    def get_home_sprite(self, filled=False):
        if filled:
            return self.filled_home_sprite
        return self.home_sprite
