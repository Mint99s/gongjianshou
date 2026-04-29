# -*- coding: utf-8 -*-
"""
玩家类
"""

import pygame
import math
from settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.image = pygame.image.load(PLAYER_IMAGE).convert_alpha()
            self.image = pygame.transform.scale(self.image, (50, 70))
        except:
            self.image = pygame.Surface((50, 70), pygame.SRCALPHA)
            self.draw_default_player()
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 物理属性
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        
        # 游戏属性
        self.health = PLAYER_MAX_HEALTH
        self.max_health = PLAYER_MAX_HEALTH
        self.coins = 0
        
        # 射箭蓄力
        self.charging = False
        self.charge_level = 0
        self.facing_right = True
        
        # 无敌时间
        self.invincible = False
        self.invincible_timer = 0
        
    def draw_default_player(self):
        """绘制默认玩家图像"""
        # 身体
        pygame.draw.rect(self.image, BLUE, (10, 20, 30, 40))
        # 头
        pygame.draw.circle(self.image, PEACH, (25, 15), 12)
        # 眼睛
        pygame.draw.circle(self.image, BLACK, (30, 13), 3)
        # 手臂（持弓）
        pygame.draw.rect(self.image, PEACH, (35, 25, 15, 8))
        # 腿
        pygame.draw.rect(self.image, BROWN, (15, 60, 10, 10))
        pygame.draw.rect(self.image, BROWN, (30, 60, 10, 10))
        # 弓
        pygame.draw.arc(self.image, BROWN, (38, 15, 20, 35), math.radians(45), math.radians(135), 3)
        
    def update(self, platforms):
        """更新玩家状态 - 分离水平和垂直移动以提高碰撞检测可靠性"""
        # 重力
        self.velocity_y += GRAVITY
        
        # 边界检查 - 左右边界（先检查，防止移动后超出边界）
        if self.rect.left < 0:
            self.rect.left = 0
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
        
        # 水平移动
        self.rect.x += self.velocity_x
        
        # 检查水平碰撞
        self.on_ground = False
        self.check_horizontal_collision(platforms)
        
        # 垂直移动
        self.rect.y += self.velocity_y
        
        # 检查垂直碰撞
        self.check_vertical_collision(platforms)
        
        # 边界检查 - 底部边界（掉出地图）
        if self.rect.top > SCREEN_HEIGHT:
            # 掉出地图，重置到底层地板位置
            self.reset_to_safe_position(platforms)
            # 造成伤害
            self.take_damage(30)
        
        # 无敌时间更新
        if self.invincible:
            self.invincible_timer -= 1
            if self.invincible_timer <= 0:
                self.invincible = False
        
        # 蓄力更新
        if self.charging:
            if self.charge_level < PLAYER_MAX_CHARGE:
                self.charge_level += CHARGE_SPEED
            else:
                self.charge_level = PLAYER_MAX_CHARGE
                
    def check_horizontal_collision(self, platforms):
        """检查水平方向的碰撞"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            # 确保玩家在平台的垂直范围内（不是在平台上方或下方）
            if self.rect.bottom > hit.rect.top and self.rect.top < hit.rect.bottom:
                if self.velocity_x > 0:
                    # 向右移动撞到平台左侧
                    self.rect.right = hit.rect.left
                    self.velocity_x = 0
                elif self.velocity_x < 0:
                    # 向左移动撞到平台右侧
                    self.rect.left = hit.rect.right
                    self.velocity_x = 0
                    
    def check_vertical_collision(self, platforms):
        """检查垂直方向的碰撞"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            # 确保玩家在平台的水平范围内
            if self.rect.right > hit.rect.left and self.rect.left < hit.rect.right:
                if self.velocity_y > 0:
                    # 向下移动落到平台上方
                    self.rect.bottom = hit.rect.top
                    self.velocity_y = 0
                    self.on_ground = True
                elif self.velocity_y < 0:
                    # 向上移动撞到平台下方
                    self.rect.top = hit.rect.bottom
                    self.velocity_y = 0
                    
    def reset_to_safe_position(self, platforms):
        """重置玩家到安全位置（当掉出地图时）"""
        # 找到最低的平台（底层地板）
        lowest_platform = None
        for platform in platforms:
            if lowest_platform is None or platform.rect.y > lowest_platform.rect.y:
                lowest_platform = platform
        
        if lowest_platform:
            # 重置到平台上方中心位置
            self.rect.centerx = lowest_platform.rect.centerx
            self.rect.bottom = lowest_platform.rect.top
            self.velocity_x = 0
            self.velocity_y = 0
        else:
            # 如果没有平台，重置到屏幕中心
            self.rect.centerx = SCREEN_WIDTH // 2
            self.rect.bottom = SCREEN_HEIGHT - 50
            self.velocity_x = 0
            self.velocity_y = 0
                
    def jump(self):
        """跳跃"""
        if self.on_ground:
            self.velocity_y = -PLAYER_JUMP_FORCE
            self.on_ground = False
            
    def start_charge(self):
        """开始蓄力"""
        self.charging = True
        self.charge_level = 0
        
    def release_arrow(self):
        """释放箭矢"""
        if self.charge_level > 0:
            # 计算箭矢速度
            speed = MIN_ARROW_SPEED + (MAX_ARROW_SPEED - MIN_ARROW_SPEED) * (self.charge_level / PLAYER_MAX_CHARGE)
            
            # 计算箭矢方向
            direction = 1 if self.facing_right else -1
            angle = 0  # 水平射击，可扩展为向上/向下瞄准
            
            self.charging = False
            current_charge = self.charge_level
            self.charge_level = 0
            
            return speed, direction, angle, current_charge
        return None, None, None, None
        
    def take_damage(self, damage):
        """受到伤害"""
        if not self.invincible:
            self.health -= damage
            if self.health < 0:
                self.health = 0
            self.invincible = True
            self.invincible_timer = 60  # 1秒无敌
            
    def add_coins(self, value):
        """增加金币"""
        self.coins += value
        
    def is_alive(self):
        """检查是否存活"""
        return self.health > 0
        
    def draw_charge_bar(self, surface):
        """绘制蓄力条"""
        if self.charging:
            bar_width = 50
            bar_height = 8
            bar_x = self.rect.centerx - bar_width // 2
            bar_y = self.rect.top - 15
            
            # 背景
            pygame.draw.rect(surface, GRAY, (bar_x, bar_y, bar_width, bar_height))
            # 蓄力进度
            fill_width = int(bar_width * (self.charge_level / PLAYER_MAX_CHARGE))
            if self.charge_level < PLAYER_MAX_CHARGE * 0.5:
                color = GREEN
            elif self.charge_level < PLAYER_MAX_CHARGE * 0.8:
                color = YELLOW
            else:
                color = RED
            pygame.draw.rect(surface, color, (bar_x, bar_y, fill_width, bar_height))
            
    def draw_health_bar(self, surface):
        """绘制血条"""
        bar_width = 50
        bar_height = 6
        bar_x = self.rect.centerx - bar_width // 2
        bar_y = self.rect.top - 8
        
        # 背景
        pygame.draw.rect(surface, GRAY, (bar_x, bar_y, bar_width, bar_height))
        # 血量
        fill_width = int(bar_width * (self.health / self.max_health))
        pygame.draw.rect(surface, RED, (bar_x, bar_y, fill_width, bar_height))
