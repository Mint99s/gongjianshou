# -*- coding: utf-8 -*-
"""
箭矢类
"""

import pygame
import math
from settings import *

class Arrow(pygame.sprite.Sprite):
    def __init__(self, x, y, speed, direction, angle, charge_level):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.original_image = pygame.image.load(ARROW_IMAGE).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (30, 8))
        except:
            self.original_image = pygame.Surface((30, 8), pygame.SRCALPHA)
            self.draw_default_arrow()
        
        # 物理属性
        self.speed = speed
        self.direction = direction
        self.angle = angle
        self.charge_level = charge_level
        self.damage = int(charge_level * ARROW_DAMAGE_MULTIPLIER)
        
        # 速度分量
        self.velocity_x = speed * direction * math.cos(math.radians(angle))
        self.velocity_y = -speed * math.sin(math.radians(angle))
        
        # 初始位置
        self.rect = self.original_image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        # 旋转图像以匹配角度
        self.update_image_rotation()
        
    def draw_default_arrow(self):
        """绘制默认箭矢图像"""
        # 箭杆
        pygame.draw.rect(self.original_image, BROWN, (0, 3, 25, 2))
        # 箭头
        pygame.draw.polygon(self.original_image, GRAY, [(25, 4), (30, 4), (25, 1), (25, 7)])
        # 箭羽
        pygame.draw.rect(self.original_image, RED, (0, 2, 3, 2))
        pygame.draw.rect(self.original_image, RED, (0, 4, 3, 2))
        
    def update_image_rotation(self):
        """根据当前速度更新箭矢旋转"""
        # 计算旋转角度
        angle = math.degrees(math.atan2(-self.velocity_y, self.velocity_x * self.direction))
        
        # 旋转图像
        if self.direction < 0:
            angle += 180
        
        self.image = pygame.transform.rotate(self.original_image, angle)
        self.rect = self.image.get_rect(center=self.rect.center)
        
    def update(self, platforms):
        """更新箭矢状态"""
        # 重力影响
        self.velocity_y += ARROW_GRAVITY
        
        # 移动
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y
        
        # 更新旋转
        self.update_image_rotation()
        
        # 检查边界
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH or self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT:
            self.kill()
            
        # 检查平台碰撞
        if pygame.sprite.spritecollideany(self, platforms):
            self.kill()
