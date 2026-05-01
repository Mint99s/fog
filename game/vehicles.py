import pygame
import random
from .config import GameConfig


class Vehicle:
    def __init__(self, lane, speed, direction, vehicle_type=None, asset_manager=None):
        self.lane = lane
        self.speed = speed
        self.direction = direction
        self.asset_manager = asset_manager
        
        if vehicle_type is None:
            vehicle_info = random.choice(GameConfig.VEHICLE_TYPES)
            self.vehicle_type = vehicle_info['name']
            self.width = vehicle_info['width']
        else:
            self.vehicle_type = vehicle_type
            vehicle_info = next((v for v in GameConfig.VEHICLE_TYPES if v['name'] == vehicle_type), None)
            if vehicle_info:
                self.width = vehicle_info['width']
            else:
                self.width = 80
        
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
        vehicle_rect = self.get_rect()
        padding = 4
        collision_rect = pygame.Rect(
            vehicle_rect.x + padding,
            vehicle_rect.y + padding,
            vehicle_rect.width - padding * 2,
            vehicle_rect.height - padding * 2
        )
        return collision_rect.colliderect(frog_rect)
    
    def draw(self, screen):
        if self.asset_manager:
            sprite = self.asset_manager.get_vehicle_sprite(self.vehicle_type)
            if self.direction == 'left':
                sprite = pygame.transform.flip(sprite, True, False)
            screen.blit(sprite, (self.x, self.y))
        else:
            color = (200, 50, 50)
            for v in GameConfig.VEHICLE_TYPES:
                if v['name'] == self.vehicle_type:
                    color = v['color']
                    break
            pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height))


class VehicleManager:
    def __init__(self, asset_manager):
        self.asset_manager = asset_manager
        self.vehicles = []
        self.spawn_timers = {}
        self.level_config = None
        self.current_level = 1
    
    def reset(self):
        self.vehicles = []
        self.spawn_timers = {}
    
    def set_level(self, level):
        self.current_level = level
        self.level_config = GameConfig.get_level_config(level)
        self.reset()
        
        for i in range(GameConfig.ROAD_END_ROW - GameConfig.ROAD_START_ROW + 1):
            self.spawn_timers[i] = random.randint(0, 60)
    
    def update(self):
        if not self.level_config:
            return
        
        vehicle_speeds = self.level_config['vehicle_speeds']
        spawn_rates = self.level_config['vehicle_spawn_rates']
        
        for i, (lane_offset, spawn_rate) in enumerate(zip(range(GameConfig.ROAD_START_ROW, GameConfig.ROAD_END_ROW + 1), spawn_rates)):
            lane = i
            if lane not in self.spawn_timers:
                self.spawn_timers[lane] = random.randint(0, spawn_rate)
            
            self.spawn_timers[lane] += 1
            
            if self.spawn_timers[lane] >= spawn_rate:
                self.spawn_timers[lane] = 0
                
                direction = 'right' if i % 2 == 0 else 'left'
                speed = vehicle_speeds[i]
                
                new_vehicle = Vehicle(
                    lane=lane_offset,
                    speed=speed,
                    direction=direction,
                    asset_manager=self.asset_manager
                )
                self.vehicles.append(new_vehicle)
        
        for vehicle in self.vehicles[:]:
            vehicle.update()
            if vehicle.is_off_screen():
                self.vehicles.remove(vehicle)
    
    def check_collisions(self, frog):
        if not frog.alive:
            return False
        
        frog_rect = frog.get_rect()
        
        for vehicle in self.vehicles:
            if vehicle.check_collision(frog_rect):
                return True
        
        return False
    
    def draw(self, screen):
        for vehicle in self.vehicles:
            vehicle.draw(screen)
