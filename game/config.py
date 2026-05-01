class GameConfig:
    SCREEN_WIDTH = 800
    SCREEN_HEIGHT = 600
    FPS = 60
    
    GRID_SIZE = 40
    ROWS = 15
    COLS = 20
    
    LANE_HEIGHT = GRID_SIZE
    
    HOME_ROW = 0
    RIVER_START_ROW = 1
    RIVER_END_ROW = 6
    MIDDLE_GRASS_ROW = 7
    ROAD_START_ROW = 8
    ROAD_END_ROW = 12
    BOTTOM_GRASS_ROW_1 = 13
    BOTTOM_GRASS_ROW_2 = 14
    
    FROG_SIZE = 36
    FROG_SPEED = GRID_SIZE
    FROG_START_X = SCREEN_WIDTH // 2 - FROG_SIZE // 2
    FROG_START_Y = BOTTOM_GRASS_ROW_2 * LANE_HEIGHT + 2
    
    VEHICLE_TYPES = [
        {'width': 80, 'color': (200, 50, 50), 'name': 'car'},
        {'width': 120, 'color': (50, 50, 200), 'name': 'truck'},
        {'width': 60, 'color': (200, 200, 50), 'name': 'racecar'},
    ]
    
    LOG_TYPES = [
        {'width': 120, 'name': 'short_log'},
        {'width': 200, 'name': 'medium_log'},
        {'width': 280, 'name': 'long_log'},
    ]
    
    CROCODILE_WIDTH = 160
    
    INITIAL_LIVES = 3
    MAX_LEVEL = 10
    
    TIME_LIMIT = 60
    TIME_WARNING = 10
    
    HOME_POSITIONS = [
        (80, HOME_ROW * LANE_HEIGHT),
        (240, HOME_ROW * LANE_HEIGHT),
        (400, HOME_ROW * LANE_HEIGHT),
        (560, HOME_ROW * LANE_HEIGHT),
        (720, HOME_ROW * LANE_HEIGHT),
    ]
    HOME_SIZE = 60
    
    COLORS = {
        'black': (0, 0, 0),
        'white': (255, 255, 255),
        'grass': (34, 139, 34),
        'road': (50, 50, 50),
        'water': (0, 100, 200),
        'frog': (50, 205, 50),
        'frog_dark': (34, 139, 34),
        'log': (139, 90, 43),
        'log_dark': (101, 67, 33),
        'crocodile': (34, 139, 34),
        'crocodile_dark': (0, 100, 0),
        'timer_normal': (255, 255, 255),
        'timer_warning': (255, 0, 0),
        'road_line': (255, 255, 255),
    }
    
    LEVEL_CONFIGS = {
        1: {
            'vehicle_speeds': [2, 2.5, 3, 2, 2.5],
            'vehicle_spawn_rates': [120, 100, 90, 110, 100],
            'log_speeds': [2, 2.5, 2, 3, 2.5, 2],
            'log_spawn_rates': [80, 90, 85, 75, 90, 85],
            'crocodile_enabled': False,
            'crocodile_spawn_rate': 300,
            'time_limit': 60,
        },
        2: {
            'vehicle_speeds': [2.5, 3, 3.5, 2.5, 3],
            'vehicle_spawn_rates': [110, 90, 80, 100, 90],
            'log_speeds': [2.5, 3, 2.5, 3.5, 3, 2.5],
            'log_spawn_rates': [75, 85, 80, 70, 85, 80],
            'crocodile_enabled': False,
            'crocodile_spawn_rate': 280,
            'time_limit': 55,
        },
        3: {
            'vehicle_speeds': [3, 3.5, 4, 3, 3.5],
            'vehicle_spawn_rates': [100, 80, 70, 90, 80],
            'log_speeds': [3, 3.5, 3, 4, 3.5, 3],
            'log_spawn_rates': [70, 80, 75, 65, 80, 75],
            'crocodile_enabled': True,
            'crocodile_spawn_rate': 250,
            'time_limit': 50,
        },
        4: {
            'vehicle_speeds': [3.5, 4, 4.5, 3.5, 4],
            'vehicle_spawn_rates': [90, 70, 60, 80, 70],
            'log_speeds': [3.5, 4, 3.5, 4.5, 4, 3.5],
            'log_spawn_rates': [65, 75, 70, 60, 75, 70],
            'crocodile_enabled': True,
            'crocodile_spawn_rate': 220,
            'time_limit': 45,
        },
        5: {
            'vehicle_speeds': [4, 4.5, 5, 4, 4.5],
            'vehicle_spawn_rates': [80, 60, 50, 70, 60],
            'log_speeds': [4, 4.5, 4, 5, 4.5, 4],
            'log_spawn_rates': [60, 70, 65, 55, 70, 65],
            'crocodile_enabled': True,
            'crocodile_spawn_rate': 200,
            'time_limit': 40,
        },
    }
    
    @classmethod
    def get_level_config(cls, level):
        base_level = min(level, 5)
        config = cls.LEVEL_CONFIGS[base_level].copy()
        
        if level > 5:
            multiplier = 1 + (level - 5) * 0.1
            config['vehicle_speeds'] = [s * multiplier for s in config['vehicle_speeds']]
            config['log_speeds'] = [s * multiplier for s in config['log_speeds']]
            config['time_limit'] = max(30, config['time_limit'] - (level - 5) * 3)
        
        return config
