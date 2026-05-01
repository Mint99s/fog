import pygame
from .config import GameConfig


class LevelManager:
    def __init__(self):
        self.current_level = 1
        self.score = 0
        self.time_left = GameConfig.TIME_LIMIT
        self.max_time = GameConfig.TIME_LIMIT
        self.level_config = GameConfig.get_level_config(1)
        self.game_over = False
        self.level_complete = False
        self.game_won = False
    
    def reset(self):
        self.current_level = 1
        self.score = 0
        self.time_left = GameConfig.TIME_LIMIT
        self.max_time = GameConfig.TIME_LIMIT
        self.level_config = GameConfig.get_level_config(1)
        self.game_over = False
        self.level_complete = False
        self.game_won = False
    
    def next_level(self):
        if self.current_level >= GameConfig.MAX_LEVEL:
            self.game_won = True
            return False
        
        self.current_level += 1
        self.level_config = GameConfig.get_level_config(self.current_level)
        self.time_left = self.level_config['time_limit']
        self.max_time = self.level_config['time_limit']
        self.level_complete = False
        return True
    
    def update_timer(self, dt):
        if self.game_over or self.game_won:
            return
        
        self.time_left -= dt
        
        if self.time_left <= 0:
            self.time_left = 0
            return True
        
        return False
    
    def add_score(self, points):
        self.score += points
    
    def get_time_percent(self):
        if self.max_time <= 0:
            return 0
        return self.time_left / self.max_time
    
    def is_time_warning(self):
        return self.time_left <= GameConfig.TIME_WARNING
    
    def get_level_info(self):
        return {
            'level': self.current_level,
            'score': self.score,
            'time_left': self.time_left,
            'max_time': self.max_time,
            'crocodile_enabled': self.level_config.get('crocodile_enabled', False)
        }
    
    def draw_timer(self, screen, font):
        time_text = f"TIME: {int(self.time_left)}"
        
        if self.is_time_warning():
            color = GameConfig.COLORS['timer_warning']
        else:
            color = GameConfig.COLORS['timer_normal']
        
        text_surface = font.render(time_text, True, color)
        text_rect = text_surface.get_rect()
        text_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        text_rect.top = 5
        
        screen.blit(text_surface, text_rect)
    
    def draw_score(self, screen, font):
        score_text = f"SCORE: {self.score}"
        text_surface = font.render(score_text, True, GameConfig.COLORS['white'])
        text_rect = text_surface.get_rect()
        text_rect.left = 10
        text_rect.top = 5
        
        screen.blit(text_surface, text_rect)
    
    def draw_level(self, screen, font):
        level_text = f"LEVEL: {self.current_level}"
        text_surface = font.render(level_text, True, GameConfig.COLORS['white'])
        text_rect = text_surface.get_rect()
        text_rect.right = GameConfig.SCREEN_WIDTH - 10
        text_rect.top = 5
        
        screen.blit(text_surface, text_rect)
    
    def draw_lives(self, screen, frog, font, asset_manager):
        lives_text = f"LIVES:"
        text_surface = font.render(lives_text, True, GameConfig.COLORS['white'])
        text_rect = text_surface.get_rect()
        text_rect.left = 10
        text_rect.bottom = GameConfig.SCREEN_HEIGHT - 5
        
        screen.blit(text_surface, text_rect)
        
        frog_sprite = asset_manager.get_frog_sprite('up')
        frog_sprite = pygame.transform.scale(frog_sprite, (24, 24))
        
        for i in range(frog.lives):
            x = text_rect.right + 10 + i * 30
            y = GameConfig.SCREEN_HEIGHT - 28
            screen.blit(frog_sprite, (x, y))
    
    def draw_homes_status(self, screen, frog, asset_manager):
        for i, (home_x, home_y) in enumerate(GameConfig.HOME_POSITIONS):
            if i in frog.homes_filled:
                sprite = asset_manager.get_home_sprite(filled=True)
            else:
                sprite = asset_manager.get_home_sprite(filled=False)
            
            screen.blit(sprite, (home_x, home_y))
