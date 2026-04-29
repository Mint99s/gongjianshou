# -*- coding: utf-8 -*-
"""
游戏配置文件
"""

import pygame

# 屏幕尺寸
SCREEN_WIDTH = 1200
SCREEN_HEIGHT = 700
FPS = 60

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
BROWN = (139, 69, 19)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
LIGHT_BLUE = (173, 216, 230)
PURPLE = (128, 0, 128)
ORANGE = (255, 165, 0)
PINK = (255, 192, 203)

# 额外颜色定义
PEACH = (255, 218, 185)
GOLD = (255, 215, 0)
LIGHT_GRAY = (192, 192, 192)
DARK_RED = (139, 0, 0)
DARK_GREEN = (0, 100, 0)
SKY_BLUE = (135, 206, 235)

# 玩家属性
PLAYER_SPEED = 5
PLAYER_JUMP_FORCE = 15
PLAYER_MAX_HEALTH = 100
PLAYER_MAX_CHARGE = 100
CHARGE_SPEED = 2
MAX_ARROW_SPEED = 15
MIN_ARROW_SPEED = 5

# 重力
GRAVITY = 0.8

# 敌人属性
ENEMY_SPEED = 2
ENEMY_MAX_HEALTH = 50
ENEMY_DAMAGE = 10
ENEMY_DETECTION_RANGE = 300
ENEMY_ATTACK_RANGE = 50

# 箭矢属性
ARROW_DAMAGE_MULTIPLIER = 1.5
ARROW_GRAVITY = 0.3

# 平台属性
PLATFORM_HEIGHT = 40

# 金币属性
COIN_VALUE = 10

# 陷阱属性
TRAP_DAMAGE = 20
TRAP_DURATION = 60  # 帧

# Boss属性
BOSS_MAX_HEALTH = 500
BOSS_SPEED = 3
BOSS_DAMAGE = 25
BOSS_ATTACK_COOLDOWN = 120  # 帧
BOSS_PROJECTILE_SPEED = 8

# 关卡配置
LEVELS = [
    {
        "platforms": [
            (0, 600, 1200, 100),
            (300, 450, 200, 40),
            (600, 350, 200, 40),
            (900, 450, 200, 40),
        ],
        "enemies": [
            (500, 410),
            (800, 560),
        ],
        "coins": [
            (350, 400),
            (650, 300),
            (950, 400),
            (200, 550),
            (700, 550),
        ],
        "traps": [
            (400, 580, 100),
            (750, 580, 100),
        ],
        "goal": (1100, 550),
        "has_boss": False,
    },
    {
        "platforms": [
            (0, 600, 1200, 100),
            (200, 500, 150, 40),
            (450, 400, 150, 40),
            (700, 300, 150, 40),
            (950, 400, 150, 40),
            (500, 500, 150, 40),
        ],
        "enemies": [
            (300, 460),
            (550, 360),
            (800, 260),
            (1000, 360),
            (150, 560),
        ],
        "coins": [
            (250, 450),
            (500, 350),
            (750, 250),
            (1000, 350),
            (550, 450),
            (350, 550),
            (850, 550),
        ],
        "traps": [
            (100, 580, 100),
            (400, 580, 100),
            (700, 580, 100),
            (1000, 580, 100),
        ],
        "goal": (1100, 550),
        "has_boss": False,
    },
    {
        "platforms": [
            (0, 600, 1200, 100),
            (200, 450, 200, 40),
            (600, 450, 200, 40),
            (400, 300, 200, 40),
        ],
        "enemies": [
            (300, 410),
            (700, 410),
            (500, 260),
        ],
        "coins": [
            (300, 400),
            (700, 400),
            (500, 250),
            (100, 550),
            (900, 550),
        ],
        "traps": [
            (150, 580, 100),
            (450, 580, 100),
            (750, 580, 100),
            (1000, 580, 100),
        ],
        "goal": (1100, 550),
        "has_boss": True,
        "boss_position": (900, 450),
    },
]

# 图片路径
ASSETS_PATH = "assets/images/"
BACKGROUND_IMAGE = ASSETS_PATH + "background.png"
PLAYER_IMAGE = ASSETS_PATH + "player.png"
ENEMY_IMAGE = ASSETS_PATH + "enemy.png"
ARROW_IMAGE = ASSETS_PATH + "arrow.png"
PLATFORM_IMAGE = ASSETS_PATH + "platform.png"
COIN_IMAGE = ASSETS_PATH + "coin.png"
TRAP_IMAGE = ASSETS_PATH + "trap.png"
BOSS_IMAGE = ASSETS_PATH + "boss.png"
BOSS_PROJECTILE_IMAGE = ASSETS_PATH + "boss_projectile.png"
GOAL_IMAGE = ASSETS_PATH + "goal.png"
