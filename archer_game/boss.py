# -*- coding: utf-8 -*-
"""
Boss类
"""

import pygame
import random
import math
from settings import *

class Boss(pygame.sprite.Sprite):
    """Boss类"""
    def __init__(self, x, y):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.original_image = pygame.image.load(BOSS_IMAGE).convert_alpha()
            self.original_image = pygame.transform.scale(self.original_image, (100, 120))
        except:
            self.original_image = pygame.Surface((100, 120), pygame.SRCALPHA)
            self.draw_default_boss()
        
        self.image = self.original_image
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        
        # 物理属性
        self.velocity_x = 0
        self.velocity_y = 0
        self.on_ground = False
        
        # 游戏属性
        self.health = BOSS_MAX_HEALTH
        self.max_health = BOSS_MAX_HEALTH
        self.damage = BOSS_DAMAGE
        self.speed = BOSS_SPEED
        
        # AI状态
        self.state = "idle"  # idle, chase, attack, special_attack
        self.attack_cooldown = 0
        self.special_attack_cooldown = 0
        self.phase = 1  # Boss阶段
        
        # 动画
        self.animation_timer = 0
        self.facing_right = True
        
        # 死亡状态
        self.dead = False
        self.death_timer = 0
        
    def draw_default_boss(self):
        """绘制默认Boss图像"""
        # 身体（巨大的恶魔形态）
        pygame.draw.rect(self.original_image, DARK_RED, (10, 30, 80, 80))
        # 头
        pygame.draw.circle(self.original_image, DARK_RED, (50, 25), 25)
        # 角
        pygame.draw.polygon(self.original_image, GRAY, [(25, 10), (15, -10), (35, 5)])
        pygame.draw.polygon(self.original_image, GRAY, [(75, 10), (85, -10), (65, 5)])
        # 眼睛（发光的红色眼睛）
        pygame.draw.circle(self.original_image, RED, (35, 25), 6)
        pygame.draw.circle(self.original_image, RED, (65, 25), 6)
        pygame.draw.circle(self.original_image, YELLOW, (35, 25), 3)
        pygame.draw.circle(self.original_image, YELLOW, (65, 25), 3)
        # 嘴（獠牙）
        pygame.draw.rect(self.original_image, BLACK, (30, 35, 40, 10))
        pygame.draw.rect(self.original_image, WHITE, (35, 35, 5, 8))
        pygame.draw.rect(self.original_image, WHITE, (60, 35, 5, 8))
        # 手臂（巨大的爪子）
        pygame.draw.rect(self.original_image, DARK_RED, (0, 40, 10, 50))
        pygame.draw.rect(self.original_image, DARK_RED, (90, 40, 10, 50))
        # 爪子
        pygame.draw.polygon(self.original_image, GRAY, [(0, 90), (0, 110), (10, 95)])
        pygame.draw.polygon(self.original_image, GRAY, [(100, 90), (100, 110), (90, 95)])
        # 腿
        pygame.draw.rect(self.original_image, DARK_RED, (20, 105, 20, 15))
        pygame.draw.rect(self.original_image, DARK_RED, (60, 105, 20, 15))
        
    def update(self, player, platforms, projectiles):
        """更新Boss状态 - 分离水平和垂直移动以提高碰撞检测可靠性"""
        if self.dead:
            self.death_timer += 1
            if self.death_timer > 60:
                self.kill()
            return
            
        # 重力
        self.velocity_y += GRAVITY
        
        # 更新冷却
        if self.attack_cooldown > 0:
            self.attack_cooldown -= 1
        if self.special_attack_cooldown > 0:
            self.special_attack_cooldown -= 1
            
        # 更新阶段
        if self.health < self.max_health * 0.5 and self.phase == 1:
            self.phase = 2
            self.speed *= 1.3
        
        # AI行为
        self.update_ai(player, projectiles)
        
        # 边界检查 - 左右边界（先检查）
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
            # Boss掉出地图，重置到安全位置
            self.reset_to_safe_position(platforms)
            
        # 动画
        self.animation_timer += 1
        
    def check_horizontal_collision(self, platforms):
        """检查水平方向的碰撞"""
        hits = pygame.sprite.spritecollide(self, platforms, False)
        for hit in hits:
            # 确保Boss在平台的垂直范围内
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
            # 确保Boss在平台的水平范围内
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
        """重置Boss到安全位置（当掉出地图时）"""
        # 找到最低的平台（底层地板）
        lowest_platform = None
        for platform in platforms:
            if lowest_platform is None or platform.rect.y > lowest_platform.rect.y:
                lowest_platform = platform
        
        if lowest_platform:
            # 重置到屏幕中央或平台上方
            self.rect.centerx = lowest_platform.rect.centerx
            self.rect.bottom = lowest_platform.rect.top
        else:
            # 如果没有平台，重置到屏幕中央
            self.rect.centerx = SCREEN_WIDTH // 2
            self.rect.bottom = SCREEN_HEIGHT - 100
        
        self.velocity_x = 0
        self.velocity_y = 0
        
    def update_ai(self, player, projectiles):
        """更新AI行为"""
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        distance = (dx ** 2 + dy ** 2) ** 0.5
        
        # 更新朝向
        if dx > 0:
            self.facing_right = True
        else:
            self.facing_right = False
            
        # 状态机
        if self.special_attack_cooldown == 0 and distance < 400 and self.phase >= 2:
            # 特殊攻击
            self.state = "special_attack"
            self.velocity_x = 0
            self.special_attack(player, projectiles)
            self.special_attack_cooldown = 180  # 3秒
        elif self.attack_cooldown == 0 and distance < 150:
            # 普通攻击
            self.state = "attack"
            self.velocity_x = 0
            self.attack(player, projectiles)
            self.attack_cooldown = BOSS_ATTACK_COOLDOWN
        elif distance > 100:
            # 追击
            self.state = "chase"
            if dx > 0:
                self.velocity_x = self.speed
            else:
                self.velocity_x = -self.speed
        else:
            # 待机
            self.state = "idle"
            self.velocity_x = 0
            
    def attack(self, player, projectiles):
        """普通攻击（发射投射物）"""
        # 向玩家发射火球
        dx = player.rect.centerx - self.rect.centerx
        dy = player.rect.centery - self.rect.centery
        angle = math.atan2(dy, dx)
        
        projectile = BossProjectile(
            self.rect.centerx,
            self.rect.centery,
            angle,
            BOSS_PROJECTILE_SPEED
        )
        projectiles.add(projectile)
        
    def special_attack(self, player, projectiles):
        """特殊攻击（散射攻击）"""
        # 向多个方向发射投射物
        angles = [-45, -22.5, 0, 22.5, 45]
        for angle_deg in angles:
            angle_rad = math.radians(angle_deg)
            if not self.facing_right:
                angle_rad = math.pi - angle_rad
            
            projectile = BossProjectile(
                self.rect.centerx,
                self.rect.centery,
                angle_rad,
                BOSS_PROJECTILE_SPEED * 0.8
            )
            projectiles.add(projectile)
            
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
            bar_width = 200
            bar_height = 15
            bar_x = SCREEN_WIDTH // 2 - bar_width // 2
            bar_y = 20
            
            # 背景
            pygame.draw.rect(surface, DARK_GRAY, (bar_x - 2, bar_y - 2, bar_width + 4, bar_height + 4))
            pygame.draw.rect(surface, GRAY, (bar_x, bar_y, bar_width, bar_height))
            # 血量
            fill_width = int(bar_width * (self.health / self.max_health))
            if self.phase == 2:
                color = ORANGE
            else:
                color = RED
            pygame.draw.rect(surface, color, (bar_x, bar_y, fill_width, bar_height))
            
            # Boss名称
            font = pygame.font.SysFont("arial", 20, bold=True)
            text = font.render("BOSS", True, RED)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, bar_y - 20))
            surface.blit(text, text_rect)


class BossProjectile(pygame.sprite.Sprite):
    """Boss投射物类"""
    def __init__(self, x, y, angle, speed):
        super().__init__()
        # 尝试加载图片，如果失败则使用默认绘制
        try:
            self.image = pygame.image.load(BOSS_PROJECTILE_IMAGE).convert_alpha()
            self.image = pygame.transform.scale(self.image, (20, 20))
        except:
            self.image = pygame.Surface((20, 20), pygame.SRCALPHA)
            self.draw_default_projectile()
        
        self.rect = self.image.get_rect()
        self.rect.centerx = x
        self.rect.centery = y
        
        # 速度
        self.velocity_x = speed * math.cos(angle)
        self.velocity_y = speed * math.sin(angle)
        
        # 伤害
        self.damage = BOSS_DAMAGE
        
    def draw_default_projectile(self):
        """绘制默认投射物图像（火球）"""
        pygame.draw.circle(self.image, RED, (10, 10), 10)
        pygame.draw.circle(self.image, ORANGE, (10, 10), 7)
        pygame.draw.circle(self.image, YELLOW, (10, 10), 4)
        
    def update(self):
        """更新投射物状态"""
        self.rect.x += self.velocity_x
        self.rect.y += self.velocity_y
        
        # 检查边界
        if self.rect.left < 0 or self.rect.right > SCREEN_WIDTH or \
           self.rect.top < 0 or self.rect.bottom > SCREEN_HEIGHT:
            self.kill()



