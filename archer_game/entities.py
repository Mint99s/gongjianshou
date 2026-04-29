# -*- coding: utf-8 -*-
"""
游戏实体类：平台、金币、陷阱等
"""

import pygame
import math
from settings import *

class Platform(pygame.sprite.Sprite):
    """平台类"""
    def __init__(self, x, y, width, height):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.image = pygame.image.load(PLATFORM_IMAGE).convert_alpha()
            self.image = pygame.transform.scale(self.image, (width, height))
        except:
            self.image = pygame.Surface((width, height), pygame.SRCALPHA)
            self.draw_default_platform(width, height)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
    def draw_default_platform(self, width, height):
        """绘制默认平台图像"""
        # 平台主体
        pygame.draw.rect(self.image, BROWN, (0, 0, width, height))
        # 顶部草地
        pygame.draw.rect(self.image, GREEN, (0, 0, width, 10))
        # 纹理
        for i in range(0, width, 20):
            pygame.draw.line(self.image, DARK_GRAY, (i, 10), (i, height), 2)
        for j in range(10, height, 15):
            pygame.draw.line(self.image, DARK_GRAY, (0, j), (width, j), 1)


class Coin(pygame.sprite.Sprite):
    """金币类"""
    def __init__(self, x, y):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.original_image = pygame.image.load(COIN_IMAGE).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (25, 25))
        except:
            self.original_image = pygame.Surface((25, 25), pygame.SRCALPHA)
            self.draw_default_coin()
        
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        # 旋转动画
        self.rotation_angle = 0
        self.rotation_speed = 5
        
    def draw_default_coin(self):
        """绘制默认金币图像"""
        # 金币外圆
        pygame.draw.circle(self.original_image, YELLOW, (12, 12), 12)
        # 金币内圆
        pygame.draw.circle(self.original_image, ORANGE, (12, 12), 8)
        # 金币符号
        pygame.draw.line(self.original_image, GOLD, (12, 5), (12, 19), 3)
        pygame.draw.line(self.original_image, GOLD, (8, 12), (16, 12), 3)
        
    def update(self):
        """更新金币状态（旋转动画）"""
        self.rotation_angle += self.rotation_speed
        if self.rotation_angle >= 360:
            self.rotation_angle = 0
        
        # 旋转图像（模拟3D旋转效果）
        scale_x = abs(math.cos(math.radians(self.rotation_angle)))
        new_width = int(25 * scale_x)
        if new_width < 1:
            new_width = 1
        
        self.image = pygame.transform.scale(self.original_image, (new_width, 25))
        self.rect = self.image.get_rect(center=self.rect.center)


class Trap(pygame.sprite.Sprite):
    """陷阱类"""
    def __init__(self, x, y, width):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.image = pygame.image.load(TRAP_IMAGE).convert_alpha()
            self.image = pygame.transform.scale(self.image, (width, 20))
        except:
            self.image = pygame.Surface((width, 20), pygame.SRCALPHA)
            self.draw_default_trap(width)
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 陷阱属性
        self.damage = TRAP_DAMAGE
        self.duration = TRAP_DURATION
        
    def draw_default_trap(self, width):
        """绘制默认陷阱图像（尖刺）"""
        spike_count = width // 15
        spike_width = width // spike_count
        
        for i in range(spike_count):
            x = i * spike_width
            # 尖刺三角形
            pygame.draw.polygon(self.image, GRAY, [
                (x, 20),
                (x + spike_width // 2, 0),
                (x + spike_width, 20)
            ])
            # 尖刺高光
            pygame.draw.polygon(self.image, LIGHT_GRAY, [
                (x + spike_width // 2, 5),
                (x + spike_width // 4, 15),
                (x + 3 * spike_width // 4, 15)
            ])
            
    def get_damage(self):
        """获取陷阱伤害"""
        return self.damage


class Goal(pygame.sprite.Sprite):
    """目标点类（关卡终点）"""
    def __init__(self, x, y):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.original_image = pygame.image.load(GOAL_IMAGE).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (50, 60))
        except:
            self.original_image = pygame.Surface((50, 60), pygame.SRCALPHA)
            self.draw_default_goal()
        
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        # 动画
        self.pulse_scale = 1.0
        self.pulse_direction = 1
        self.pulse_speed = 0.02
        
    def draw_default_goal(self):
        """绘制默认目标图像（旗帜）"""
        # 旗杆
        pygame.draw.rect(self.original_image, BROWN, (5, 0, 5, 60))
        # 旗帜
        pygame.draw.polygon(self.original_image, RED, [
            (10, 5),
            (50, 20),
            (10, 35)
        ])
        # 星星装饰
        pygame.draw.circle(self.original_image, YELLOW, (30, 20), 5)
        
    def update(self):
        """更新目标状态（脉动动画）"""
        self.pulse_scale += self.pulse_speed * self.pulse_direction
        
        if self.pulse_scale >= 1.2:
            self.pulse_direction = -1
        elif self.pulse_scale <= 0.8:
            self.pulse_direction = 1
        
        # 缩放图像
        new_width = int(50 * self.pulse_scale)
        new_height = int(60 * self.pulse_scale)
        self.image = pygame.transform.scale(self.original_image, (new_width, new_height))
        self.rect = self.image.get_rect(center=self.rect.center)



