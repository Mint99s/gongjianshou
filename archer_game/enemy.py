# -*- coding: utf-8 -*-
"""
敌人类
"""

import pygame
import random
from settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.image = pygame.image.load(ENEMY_IMAGE).convert_alpha()
            self.image = pygame.transform.scale(self.image, (40, 50))
        except:
            self.image = pygame.Surface((40, 50), pygame.SRCALPHA)
            self.draw_default_enemy()
        
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 物理属性
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        
        # AI状态
        self.state = "patrol"  # patrol, chase, attack
        self.patrol_direction = random.choice([-1, 1])
        self.patrol_range = 150
        self.start_x = x
        
        # 游戏属性
        self.health = ENEMY_MAX_HEALTH
        self.max_health = ENEMY_MAX_HEALTH
        self.damage = ENEMY_DAMAGE
        self.attack_cooldown = 0
        
        # 死亡动画
        self.dead = False
        self.death_timer = 0
        
    def draw_default_enemy(self):
        """绘制默认敌人图像"""
        # 身体
        pygame.draw.rect(self.image, PURPLE, (5, 15, 30, 30))
        # 头
        pygame.draw.circle(self.image, PURPLE, (20, 10), 10)
        # 眼睛（凶狠的红色眼睛）
        pygame.draw.circle(self.image, RED, (15, 8), 3)
        pygame.draw.circle(self.image, RED, (25, 8), 3)
        # 牙齿
        pygame.draw.rect(self.image, WHITE, (15, 14, 4, 3))
        pygame.draw.rect(self.image, WHITE, (22, 14, 4, 3))
        # 手臂
        pygame.draw.rect(self.image, PURPLE, (0, 20, 5, 15))
        pygame.draw.rect(self.image, PURPLE, (35, 20, 5, 15))
        # 腿
        pygame.draw.rect(self.image, PURPLE, (8, 45, 10, 5))
        pygame.draw.rect(self.image, PURPLE, (22, 45, 10, 5))
        
    def update(self, player, platforms):
        """更新敌人状态 - 分离水平和垂直移动以提高碰撞检测可靠性"""
        if self.dead:
            self.death_timer += 1
            if self.death_timer > 30:
                self.kill()
            return
            
        # 重力
        self.velocity_y += GRAVITY
        
        # 更新攻击冷却
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
            
        # AI行为
        self.update_ai(player)
        
        # 边界检查 - 左右边界（先检查）
        if self.rect.left < 0:
            self.rect.left = 0
            self.patrol_direction = 1
        if self.rect.right > SCREEN_WIDTH:
            self.rect.right = SCREEN_WIDTH
            self.patrol_direction = -1
        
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
            # 敌人掉出地图，重置到安全位置
            self.reset_to_safe_position(platforms)
            
    def check_horizontal_collision(self, platforms):
        """检查水平方向的碰撞"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            # 确保敌人在平台的垂直范围内
            if self.rect.bottom > hit.rect.top and self.rect.top < hit.rect.bottom:
                if self.velocity_x > 0:
                    # 向右移动撞到平台左侧
                    self.rect.right = hit.rect.left
                    self.velocity_x = 0
                    self.patrol_direction = -1
                elif self.velocity_x < 0:
                    # 向左移动撞到平台右侧
                    self.rect.left = hit.rect.right
                    self.velocity_x = 0
                    self.patrol_direction = 1
                    
    def check_vertical_collision(self, platforms):
        """检查垂直方向的碰撞"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            # 确保敌人在平台的水平范围内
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
        """重置敌人到安全位置（当掉出地图时）"""
        # 找到最低的平台（底层地板）
        lowest_platform = None
        for platform in platforms:
            if lowest_platform is None or platform.rect.y > lowest_platform.rect.y:
                lowest_platform = platform
        
        if lowest_platform:
            # 重置到起始位置或平台上方
            self.rect.x = self.start_x
            # 确保在平台水平范围内
            if self.start_x < lowest_platform.rect.left:
                self.rect.x = lowest_platform.rect.left + 50
            elif self.start_x > lowest_platform.rect.right - self.rect.width:
                self.rect.x = lowest_platform.rect.right - self.rect.width - 50
            self.rect.bottom = lowest_platform.rect.top
        else:
            # 如果没有平台，重置到起始位置
            self.rect.x = self.start_x
            self.rect.y = 0
        
        self.velocity_x = 0
        self.velocity_y = 0
        self.patrol_direction = random.choice([-1, 1])
            
    def update_ai(self, player):
        """更新AI行为"""
        # 计算与玩家的距离
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = (dx ** 2 + dy ** 2) ** 0.5
        
        # 状态机
        if distance < ENEMY_ATTACK_RANGE and self.attack_cooldown == 0:
            # 攻击状态
            self.state = "attack"
            self.velocity_x = 0
            if self.attack_cooldown == 0:
                self.attack(player)
                self.attack_cooldown = 60  # 1秒攻击间隔
        elif distance < ENEMY_DETECTION_RANGE:
            # 追击状态
            self.state = "chase"
            if dx > 0:
                self.velocity_x = ENEMY_SPEED
                self.patrol_direction = 1
            else:
                self.velocity_x = -ENEMY_SPEED
                self.patrol_direction = -1
        else:
            # 巡逻状态
            self.state = "patrol"
            self.velocity_x = ENEMY_SPEED * self.patrol_direction * 0.5
            
            # 巡逻范围检查
            if self.rect.x > self.start_x + self.patrol_range:
                self.patrol_direction = -1
            elif self.rect.x < self.start_x - self.patrol_range:
                self.patrol_direction = 1
                
    def attack(self, player):
        """攻击玩家"""
        # 简单的近战攻击，实际可以扩展为投射物攻击
        pass
        
    def take_damage(self, damage):
        """受到伤害"""
        self.health -= damage
        if self.health <= 0:
            self.dead = True
            self.health = 0
            
    def is_alive(self):
        """检查是否存活"""
        return not self.dead
        
    def draw_health_bar(self, surface):
        """绘制血条"""
        if not self.dead:
            bar_width = 40
            bar_height = 5
            bar_x = self.rect.centerx - bar_width // 2
            bar_y = self.rect.top - 8
            
            # 背景
            pygame.draw.rect(surface, GRAY, (bar_x, bar_y, bar_width, bar_height))
            # 血量
            fill_width = int(bar_width * (self.health / self.max_health))
            pygame.draw.rect(surface, RED, (bar_x, bar_y, fill_width, bar_height))
