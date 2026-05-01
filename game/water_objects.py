import pygame
import random
from .config import GameConfig


class Log:
    def __init__(self, lane, speed, direction, log_type=None, asset_manager=None):
        self.lane = lane
        self.speed = speed
        self.direction = direction
        self.asset_manager = asset_manager
        
        if log_type is None:
            log_info = random.choice(GameConfig.LOG_TYPES)
            self.log_type = log_info['name']
            self.width = log_info['width']
        else:
            self.log_type = log_type
            log_info = next((l for l in GameConfig.LOG_TYPES if l['name'] == log_type), None)
            if log_info:
                self.width = log_info['width']
            else:
                self.width = 120
        
        self.height = 36
        self.y = lane * GameConfig.LANE_HEIGHT + 2
        
        if direction == 'right':
            self.x = -self.width
            self.speed = abs(speed)
        else:
            self.x = GameConfig.SCREEN_WIDTH
            self.speed = -abs(speed)
    
    def update(self):
        self.x += self.speed
    
    def is_off_screen(self):
        if self.direction == 'right':
            return self.x > GameConfig.SCREEN_WIDTH
        else:
            return self.x + self.width < 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def check_ride(self, frog_rect):
        log_rect = self.get_rect()
        
        padding = 8
        ride_rect = pygame.Rect(
            log_rect.x + padding,
            log_rect.y,
            log_rect.width - padding * 2,
            log_rect.height
        )
        
        return ride_rect.colliderect(frog_rect)
    
    def draw(self, screen):
        if self.asset_manager:
            sprite = self.asset_manager.get_log_sprite(self.log_type)
            if self.direction == 'left':
                sprite = pygame.transform.flip(sprite, True, False)
            screen.blit(sprite, (self.x, self.y))
        else:
            pygame.draw.rect(screen, GameConfig.COLORS['log'], (self.x, self.y, self.width, self.height))


class Crocodile:
    def __init__(self, lane, speed, direction, asset_manager=None):
        self.lane = lane
        self.speed = speed
        self.direction = direction
        self.asset_manager = asset_manager
        
        self.width = GameConfig.CROCODILE_WIDTH
        self.height = 36
        self.y = lane * GameConfig.LANE_HEIGHT + 2
        
        if direction == 'right':
            self.x = -self.width
            self.speed = abs(speed)
        else:
            self.x = GameConfig.SCREEN_WIDTH
            self.speed = -abs(speed)
    
    def update(self):
        self.x += self.speed
    
    def is_off_screen(self):
        if self.direction == 'right':
            return self.x > GameConfig.SCREEN_WIDTH
        else:
            return self.x + self.width < 0
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.width, self.height)
    
    def check_collision(self, frog_rect):
        croc_rect = self.get_rect()
        padding = 4
        collision_rect = pygame.Rect(
            croc_rect.x + padding,
            croc_rect.y + padding,
            croc_rect.width - padding * 2,
            croc_rect.height - padding * 2
        )
        return collision_rect.colliderect(frog_rect)
    
    def check_head_collision(self, frog_rect):
        if self.direction == 'right':
            head_rect = pygame.Rect(
                self.x + self.width - 40,
                self.y + 2,
                40,
                self.height - 4
            )
        else:
            head_rect = pygame.Rect(
                self.x,
                self.y + 2,
                40,
                self.height - 4
            )
        
        padding = 2
        safe_rect = pygame.Rect(
            head_rect.x + padding,
            head_rect.y + padding,
            head_rect.width - padding * 2,
            head_rect.height - padding * 2
        )
        
        return safe_rect.colliderect(frog_rect)
    
    def check_body_ride(self, frog_rect):
        if self.direction == 'right':
            body_rect = pygame.Rect(
                self.x,
                self.y,
                self.width - 40,
                self.height
            )
        else:
            body_rect = pygame.Rect(
                self.x + 40,
                self.y,
                self.width - 40,
                self.height
            )
        
        padding = 8
        ride_rect = pygame.Rect(
            body_rect.x + padding,
            body_rect.y,
            body_rect.width - padding * 2,
            body_rect.height
        )
        
        return ride_rect.colliderect(frog_rect)
    
    def draw(self, screen):
        if self.asset_manager:
            sprite = self.asset_manager.get_crocodile_sprite()
            if self.direction == 'left':
                sprite = pygame.transform.flip(sprite, True, False)
            screen.blit(sprite, (self.x, self.y))
        else:
            pygame.draw.rect(screen, GameConfig.COLORS['crocodile'], (self.x, self.y, self.width, self.height))


class WaterObjectManager:
    def __init__(self, asset_manager):
        self.asset_manager = asset_manager
        self.logs = []
        self.crocodiles = []
        self.log_spawn_timers = {}
        self.crocodile_spawn_timer = 0
        self.level_config = None
        self.current_level = 1
    
    def reset(self):
        self.logs = []
        self.crocodiles = []
        self.log_spawn_timers = {}
        self.crocodile_spawn_timer = 0
    
    def set_level(self, level):
        self.current_level = level
        self.level_config = GameConfig.get_level_config(level)
        self.reset()
        
        for i in range(GameConfig.RIVER_END_ROW - GameConfig.RIVER_START_ROW + 1):
            self.log_spawn_timers[i] = random.randint(0, 40)
    
    def update(self):
        if not self.level_config:
            return
        
        log_speeds = self.level_config['log_speeds']
        log_spawn_rates = self.level_config['log_spawn_rates']
        crocodile_enabled = self.level_config['crocodile_enabled']
        crocodile_spawn_rate = self.level_config['crocodile_spawn_rate']
        
        for i, (lane_offset, spawn_rate) in enumerate(zip(range(GameConfig.RIVER_START_ROW, GameConfig.RIVER_END_ROW + 1), log_spawn_rates)):
            lane = i
            if lane not in self.log_spawn_timers:
                self.log_spawn_timers[lane] = random.randint(0, spawn_rate)
            
            self.log_spawn_timers[lane] += 1
            
            if self.log_spawn_timers[lane] >= spawn_rate:
                self.log_spawn_timers[lane] = 0
                
                direction = 'right' if i % 2 == 0 else 'left'
                speed = log_speeds[i]
                
                new_log = Log(
                    lane=lane_offset,
                    speed=speed,
                    direction=direction,
                    asset_manager=self.asset_manager
                )
                self.logs.append(new_log)
        
        if crocodile_enabled:
            self.crocodile_spawn_timer += 1
            
            if self.crocodile_spawn_timer >= crocodile_spawn_rate:
                self.crocodile_spawn_timer = 0
                
                random_lane_offset = random.randint(GameConfig.RIVER_START_ROW, GameConfig.RIVER_END_ROW)
                lane_index = random_lane_offset - GameConfig.RIVER_START_ROW
                direction = 'right' if lane_index % 2 == 0 else 'left'
                
                if lane_index < len(log_speeds):
                    speed = log_speeds[lane_index]
                else:
                    speed = 2.0
                
                new_crocodile = Crocodile(
                    lane=random_lane_offset,
                    speed=speed,
                    direction=direction,
                    asset_manager=self.asset_manager
                )
                self.crocodiles.append(new_crocodile)
        
        for log in self.logs[:]:
            log.update()
            if log.is_off_screen():
                self.logs.remove(log)
        
        for crocodile in self.crocodiles[:]:
            crocodile.update()
            if crocodile.is_off_screen():
                self.crocodiles.remove(crocodile)
    
    def check_log_collision(self, frog):
        if not frog.alive:
            return None
        
        frog_rect = frog.get_rect()
        
        for log in self.logs:
            if log.check_ride(frog_rect):
                return log
        
        return None
    
    def check_crocodile_collision(self, frog):
        if not frog.alive:
            return False, None
        
        frog_rect = frog.get_rect()
        
        for crocodile in self.crocodiles:
            if crocodile.check_head_collision(frog_rect):
                return True, None
            
            if crocodile.check_body_ride(frog_rect):
                return False, crocodile
        
        return False, None
    
    def draw(self, screen):
        for log in self.logs:
            log.draw(screen)
        
        for crocodile in self.crocodiles:
            crocodile.draw(screen)
