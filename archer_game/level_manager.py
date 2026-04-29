# -*- coding: utf-8 -*-
"""
关卡管理器
"""

import pygame
from settings import *
from entities import Platform, Coin, Trap, Goal
from enemy import Enemy
from boss import Boss

class LevelManager:
    """关卡管理器类"""
    def __init__(self):
        self.current_level = 0
        self.total_levels = len(LEVELS)
        
    def load_level(self, level_index):
        """加载指定关卡"""
        if 0 <= level_index < self.total_levels:
            self.current_level = level_index
            level_data = LEVELS[level_index]
            
            # 创建精灵组
            platforms = pygame.sprite.Group()
            enemies = pygame.sprite.Group()
            coins = pygame.sprite.Group()
            traps = pygame.sprite.Group()
            
            # 创建平台
            for platform_data in level_data["platforms"]:
                x, y, width, height = platform_data
                platform = Platform(x, y, width, height)
                platforms.add(platform)
                
            # 创建敌人
            for enemy_data in level_data["enemies"]:
                x, y = enemy_data
                enemy = Enemy(x, y)
                enemies.add(enemy)
                
            # 创建金币
            for coin_data in level_data["coins"]:
                x, y = coin_data
                coin = Coin(x, y)
                coins.add(coin)
                
            # 创建陷阱
            for trap_data in level_data["traps"]:
                x, y, width = trap_data
                trap = Trap(x, y, width)
                traps.add(trap)
                
            # 创建目标点
            goal_x, goal_y = level_data["goal"]
            goal = Goal(goal_x, goal_y)
            
            # 创建Boss
            boss = None
            if level_data["has_boss"]:
                boss_x, boss_y = level_data["boss_position"]
                boss = Boss(boss_x, boss_y)
                
            return platforms, enemies, coins, traps, goal, boss
        return None, None, None, None, None, None
        
    def next_level(self):
        """进入下一关"""
        if self.current_level < self.total_levels - 1:
            self.current_level += 1
            return True
        return False
        
    def is_last_level(self):
        """检查是否是最后一关"""
        return self.current_level == self.total_levels - 1
        
    def get_level_info(self):
        """获取当前关卡信息"""
        return {
            "current_level": self.current_level + 1,
            "total_levels": self.total_levels,
            "has_boss": LEVELS[self.current_level]["has_boss"]
        }


class GameState:
    """游戏状态类"""
    def __init__(self):
        self.state = "menu"  # menu, playing, paused, victory, game_over
        self.score = 0
        self.coins = 0
        self.health = PLAYER_MAX_HEALTH
        
    def set_state(self, new_state):
        """设置游戏状态"""
        self.state = new_state
        
    def get_state(self):
        """获取游戏状态"""
        return self.state
        
    def add_score(self, value):
        """增加分数"""
        self.score += value
        
    def add_coins(self, value):
        """增加金币"""
        self.coins += value
        
    def reset(self):
        """重置游戏状态"""
        self.score = 0
        self.coins = 0
        self.health = PLAYER_MAX_HEALTH
