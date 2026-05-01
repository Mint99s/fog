import pygame
import sys
from .config import GameConfig
from .assets import AssetManager
from .player import Frog
from .vehicles import VehicleManager
from .water_objects import WaterObjectManager
from .level import LevelManager


class Game:
    def __init__(self):
        pygame.init()
        
        self.screen = pygame.display.set_mode((GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT))
        pygame.display.set_caption("Frogger - 青蛙过河")
        self.clock = pygame.time.Clock()
        self.running = True
        
        chinese_fonts = ['microsoftyahei', 'simhei', 'simsun', 'msyh', 'arial']
        selected_font = None
        
        for font_name in chinese_fonts:
            try:
                test_font = pygame.font.SysFont(font_name, 20)
                if test_font:
                    selected_font = font_name
                    break
            except:
                continue
        
        if selected_font:
            self.font_small = pygame.font.SysFont(selected_font, 20)
            self.font_medium = pygame.font.SysFont(selected_font, 28)
            self.font_large = pygame.font.SysFont(selected_font, 48)
        else:
            self.font_small = pygame.font.Font(None, 20)
            self.font_medium = pygame.font.Font(None, 28)
            self.font_large = pygame.font.Font(None, 48)
        
        self.asset_manager = AssetManager()
        self.asset_manager.generate_all_assets()
        
        self.frog = Frog(self.asset_manager)
        self.vehicle_manager = VehicleManager(self.asset_manager)
        self.water_object_manager = WaterObjectManager(self.asset_manager)
        self.level_manager = LevelManager()
        
        self.game_state = 'start'
        self.death_delay = 0
        self.level_transition_delay = 0
        self.dt = 0
    
    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            if event.type == pygame.KEYDOWN:
                if self.game_state == 'start':
                    if event.key == pygame.K_SPACE:
                        self.start_game()
                
                elif self.game_state == 'playing':
                    if self.frog.alive:
                        if event.key == pygame.K_UP or event.key == pygame.K_w:
                            self.frog.move('up')
                        elif event.key == pygame.K_DOWN or event.key == pygame.K_s:
                            self.frog.move('down')
                        elif event.key == pygame.K_LEFT or event.key == pygame.K_a:
                            self.frog.move('left')
                        elif event.key == pygame.K_RIGHT or event.key == pygame.K_d:
                            self.frog.move('right')
                
                elif self.game_state == 'game_over':
                    if event.key == pygame.K_SPACE:
                        self.start_game()
                
                elif self.game_state == 'victory':
                    if event.key == pygame.K_SPACE:
                        self.start_game()
    
    def start_game(self):
        self.frog = Frog(self.asset_manager)
        self.vehicle_manager = VehicleManager(self.asset_manager)
        self.water_object_manager = WaterObjectManager(self.asset_manager)
        self.level_manager = LevelManager()
        
        self.vehicle_manager.set_level(1)
        self.water_object_manager.set_level(1)
        
        self.game_state = 'playing'
        self.death_delay = 0
        self.level_transition_delay = 0
    
    def next_level(self):
        if self.level_manager.next_level():
            self.frog.reset_position()
            self.frog.homes_filled = []
            self.vehicle_manager.set_level(self.level_manager.current_level)
            self.water_object_manager.set_level(self.level_manager.current_level)
            self.game_state = 'playing'
            self.level_transition_delay = 0
        else:
            self.game_state = 'victory'
    
    def handle_frog_death(self):
        if self.death_delay <= 0:
            self.frog.die()
            
            if self.frog.lives <= 0:
                self.level_manager.game_over = True
                self.game_state = 'game_over'
            else:
                self.death_delay = 60
        else:
            self.death_delay -= 1
            if self.death_delay <= 0:
                self.frog.reset_position()
    
    def update(self):
        if self.game_state == 'playing':
            self.dt = self.clock.get_time() / 1000.0
            
            if self.level_manager.update_timer(self.dt):
                self.handle_frog_death()
            
            if not self.frog.alive:
                self.handle_frog_death()
                return
            
            self.vehicle_manager.update()
            self.water_object_manager.update()
            
            if self.frog.is_in_road():
                if self.vehicle_manager.check_collisions(self.frog):
                    self.handle_frog_death()
                    return
            
            if self.frog.is_in_river():
                log = self.water_object_manager.check_log_collision(self.frog)
                croc_danger, croc_ride = self.water_object_manager.check_crocodile_collision(self.frog)
                
                if croc_danger:
                    self.handle_frog_death()
                    return
                
                if log:
                    self.frog.is_on_log = True
                    self.frog.current_log = log
                    self.frog.move_with_log(log.speed)
                elif croc_ride:
                    self.frog.is_on_log = True
                    self.frog.current_log = croc_ride
                    self.frog.move_with_log(croc_ride.speed)
                else:
                    self.frog.is_on_log = False
                    self.frog.current_log = None
                    self.handle_frog_death()
                    return
            else:
                self.frog.is_on_log = False
                self.frog.current_log = None
            
            if self.frog.get_current_row() == GameConfig.HOME_ROW:
                if self.frog.check_home_collision():
                    self.level_manager.add_score(self.frog.score - self.level_manager.score)
                    self.level_manager.score = self.frog.score
                    
                    if self.frog.check_all_homes_filled():
                        self.level_manager.level_complete = True
                        self.level_manager.add_score(int(self.level_manager.time_left * 10))
                        self.game_state = 'level_complete'
                        self.level_transition_delay = 120
                    else:
                        self.frog.reset_position()
                else:
                    self.handle_frog_death()
                    return
    
    def draw_background(self):
        for row in range(GameConfig.ROWS):
            y = row * GameConfig.LANE_HEIGHT
            
            if row in [GameConfig.HOME_ROW, GameConfig.MIDDLE_GRASS_ROW, 
                      GameConfig.BOTTOM_GRASS_ROW_1, GameConfig.BOTTOM_GRASS_ROW_2]:
                color = GameConfig.COLORS['grass']
            elif GameConfig.ROAD_START_ROW <= row <= GameConfig.ROAD_END_ROW:
                color = GameConfig.COLORS['road']
            elif GameConfig.RIVER_START_ROW <= row <= GameConfig.RIVER_END_ROW:
                color = GameConfig.COLORS['water']
            else:
                color = GameConfig.COLORS['black']
            
            pygame.draw.rect(self.screen, color, (0, y, GameConfig.SCREEN_WIDTH, GameConfig.LANE_HEIGHT))
    
    def draw_homes(self):
        self.level_manager.draw_homes_status(self.screen, self.frog, self.asset_manager)
    
    def draw_ui(self):
        self.level_manager.draw_score(self.screen, self.font_small)
        self.level_manager.draw_timer(self.screen, self.font_small)
        self.level_manager.draw_level(self.screen, self.font_small)
        self.level_manager.draw_lives(self.screen, self.frog, self.font_small, self.asset_manager)
    
    def draw_start_screen(self):
        self.screen.fill(GameConfig.COLORS['grass'])
        
        title_text = self.font_large.render("FROGGER", True, (255, 255, 0))
        title_rect = title_text.get_rect()
        title_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        title_rect.centery = GameConfig.SCREEN_HEIGHT // 3
        self.screen.blit(title_text, title_rect)
        
        subtext = self.font_medium.render("青蛙过河", True, (255, 255, 255))
        subtext_rect = subtext.get_rect()
        subtext_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        subtext_rect.top = title_rect.bottom + 20
        self.screen.blit(subtext, subtext_rect)
        
        instructions = [
            "使用方向键或WASD移动青蛙",
            "避开车辆，借助木头过河",
            "填满所有安全区完成关卡",
            "小心鳄鱼！",
            "",
            "按空格键开始游戏"
        ]
        
        for i, text in enumerate(instructions):
            text_surface = self.font_small.render(text, True, (255, 255, 255))
            text_rect = text_surface.get_rect()
            text_rect.centerx = GameConfig.SCREEN_WIDTH // 2
            text_rect.top = subtext_rect.bottom + 40 + i * 30
            self.screen.blit(text_surface, text_rect)
    
    def draw_level_complete_screen(self):
        if self.level_transition_delay > 0:
            self.level_transition_delay -= 1
            if self.level_transition_delay <= 0:
                self.next_level()
        
        overlay = pygame.Surface((GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render(f"Level {self.level_manager.current_level} Complete!", True, (0, 255, 0))
        text_rect = text.get_rect()
        text_rect.center = (GameConfig.SCREEN_WIDTH // 2, GameConfig.SCREEN_HEIGHT // 2)
        self.screen.blit(text, text_rect)
        
        score_text = self.font_medium.render(f"Score: {self.level_manager.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect()
        score_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        score_rect.top = text_rect.bottom + 20
        self.screen.blit(score_text, score_rect)
    
    def draw_game_over_screen(self):
        overlay = pygame.Surface((GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render("GAME OVER", True, (255, 0, 0))
        text_rect = text.get_rect()
        text_rect.center = (GameConfig.SCREEN_WIDTH // 2, GameConfig.SCREEN_HEIGHT // 2 - 50)
        self.screen.blit(text, text_rect)
        
        score_text = self.font_medium.render(f"Final Score: {self.level_manager.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect()
        score_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        score_rect.top = text_rect.bottom + 30
        self.screen.blit(score_text, score_rect)
        
        level_text = self.font_medium.render(f"Level Reached: {self.level_manager.current_level}", True, (255, 255, 255))
        level_rect = level_text.get_rect()
        level_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        level_rect.top = score_rect.bottom + 20
        self.screen.blit(level_text, level_rect)
        
        restart_text = self.font_medium.render("Press SPACE to Restart", True, (255, 255, 0))
        restart_rect = restart_text.get_rect()
        restart_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        restart_rect.top = level_rect.bottom + 40
        self.screen.blit(restart_text, restart_rect)
    
    def draw_victory_screen(self):
        overlay = pygame.Surface((GameConfig.SCREEN_WIDTH, GameConfig.SCREEN_HEIGHT))
        overlay.set_alpha(180)
        overlay.fill((0, 0, 0))
        self.screen.blit(overlay, (0, 0))
        
        text = self.font_large.render("YOU WIN!", True, (255, 215, 0))
        text_rect = text.get_rect()
        text_rect.center = (GameConfig.SCREEN_WIDTH // 2, GameConfig.SCREEN_HEIGHT // 2 - 50)
        self.screen.blit(text, text_rect)
        
        score_text = self.font_medium.render(f"Final Score: {self.level_manager.score}", True, (255, 255, 255))
        score_rect = score_text.get_rect()
        score_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        score_rect.top = text_rect.bottom + 30
        self.screen.blit(score_text, score_rect)
        
        restart_text = self.font_medium.render("Press SPACE to Play Again", True, (0, 255, 0))
        restart_rect = restart_text.get_rect()
        restart_rect.centerx = GameConfig.SCREEN_WIDTH // 2
        restart_rect.top = score_rect.bottom + 40
        self.screen.blit(restart_text, restart_rect)
    
    def draw(self):
        self.screen.fill(GameConfig.COLORS['black'])
        
        if self.game_state == 'start':
            self.draw_start_screen()
        
        elif self.game_state == 'playing':
            self.draw_background()
            self.draw_homes()
            self.water_object_manager.draw(self.screen)
            self.vehicle_manager.draw(self.screen)
            self.frog.draw(self.screen)
            self.draw_ui()
        
        elif self.game_state == 'level_complete':
            self.draw_background()
            self.draw_homes()
            self.water_object_manager.draw(self.screen)
            self.vehicle_manager.draw(self.screen)
            self.draw_level_complete_screen()
        
        elif self.game_state == 'game_over':
            self.draw_background()
            self.draw_homes()
            self.water_object_manager.draw(self.screen)
            self.vehicle_manager.draw(self.screen)
            self.draw_game_over_screen()
        
        elif self.game_state == 'victory':
            self.draw_background()
            self.draw_homes()
            self.draw_victory_screen()
        
        pygame.display.flip()
    
    def run(self):
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(GameConfig.FPS)
        
        pygame.quit()
        sys.exit()
