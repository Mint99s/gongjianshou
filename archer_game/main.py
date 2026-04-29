# -*- coding: utf-8 -*-
"""
横版弓箭手冒险游戏
主文件
"""

import pygame
import sys
import os

# 设置工作目录
os.chdir(os.path.dirname(os.path.abspath(__file__)))

from settings import *
from player import Player
from arrow import Arrow
from level_manager import LevelManager, GameState

# 初始化Pygame
pygame.init()

# 设置中文字体
try:
    font = pygame.font.SysFont("simhei", 36)
    small_font = pygame.font.SysFont("simhei", 24)
    title_font = pygame.font.SysFont("simhei", 72, bold=True)
except:
    font = pygame.font.SysFont("arial", 36)
    small_font = pygame.font.SysFont("arial", 24)
    title_font = pygame.font.SysFont("arial", 72, bold=True)

# 创建屏幕
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("横版弓箭手冒险游戏")

# 时钟
clock = pygame.time.Clock()

# 背景
background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
background.fill(LIGHT_BLUE)

# 绘制默认背景
def draw_default_background():
    """绘制默认背景"""
    # 天空渐变
    for y in range(SCREEN_HEIGHT // 2):
        color = (135 - y // 4, 206 - y // 4, 235 - y // 4)
        pygame.draw.line(background, color, (0, y), (SCREEN_WIDTH, y))
    
    # 地面
    pygame.draw.rect(background, BROWN, (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 100))
    pygame.draw.rect(background, GREEN, (0, SCREEN_HEIGHT - 100, SCREEN_WIDTH, 20))
    
    # 云朵
    def draw_cloud(x, y, size):
        pygame.draw.circle(background, WHITE, (x, y), size)
        pygame.draw.circle(background, WHITE, (x + size, y - size // 2), size // 2)
        pygame.draw.circle(background, WHITE, (x + size * 2, y), size)
        
    draw_cloud(100, 80, 30)
    draw_cloud(400, 60, 40)
    draw_cloud(800, 90, 35)
    draw_cloud(1100, 50, 25)
    
    # 远处的山
    pygame.draw.polygon(background, (100, 150, 100), [(0, 500), (200, 300), (400, 500)])
    pygame.draw.polygon(background, (80, 130, 80), [(300, 500), (500, 250), (700, 500)])
    pygame.draw.polygon(background, (90, 140, 90), [(600, 500), (850, 280), (1100, 500)])

# 绘制默认背景
draw_default_background()

class Game:
    """游戏主类"""
    def __init__(self):
        # 游戏状态
        self.game_state = GameState()
        self.level_manager = LevelManager()
        
        # 精灵组
        self.all_sprites = pygame.sprite.Group()
        self.platforms = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.traps = pygame.sprite.Group()
        self.arrows = pygame.sprite.Group()
        self.boss_projectiles = pygame.sprite.Group()
        
        # 游戏对象
        self.player = None
        self.goal = None
        self.boss = None
        
        # 按键状态
        self.keys_pressed = {}
        
        # 游戏消息
        self.message = ""
        self.message_timer = 0
        
    def start_game(self):
        """开始游戏"""
        self.game_state.set_state("playing")
        self.level_manager.current_level = 0
        self.game_state.reset()
        self.load_level(0)
        
    def load_level(self, level_index):
        """加载关卡"""
        # 清空精灵组
        self.all_sprites.empty()
        self.platforms.empty()
        self.enemies.empty()
        self.coins.empty()
        self.traps.empty()
        self.arrows.empty()
        self.boss_projectiles.empty()
        
        # 加载关卡数据
        platforms, enemies, coins, traps, goal, boss = self.level_manager.load_level(level_index)
        
        # 设置精灵组
        self.platforms = platforms
        self.enemies = enemies
        self.coins = coins
        self.traps = traps
        self.goal = goal
        self.boss = boss
        
        # 创建玩家
        self.player = Player(100, 500)
        
        # 添加到所有精灵组
        self.all_sprites.add(self.player)
        self.all_sprites.add(platforms)
        self.all_sprites.add(enemies)
        self.all_sprites.add(coins)
        self.all_sprites.add(traps)
        self.all_sprites.add(goal)
        if boss:
            self.all_sprites.add(boss)
            
        # 显示关卡信息
        level_info = self.level_manager.get_level_info()
        self.show_message(f"第 {level_info['current_level']} 关")
        
    def show_message(self, text):
        """显示消息"""
        self.message = text
        self.message_timer = 120  # 2秒
        
    def update(self):
        """更新游戏状态"""
        if self.game_state.get_state() != "playing":
            return
            
        # 更新消息计时器
        if self.message_timer > 0:
            self.message_timer -= 1
            
        # 处理玩家输入
        self.handle_input()
        
        # 更新玩家
        self.player.update(self.platforms)
        
        # 更新敌人
        for enemy in self.enemies:
            enemy.update(self.player, self.platforms)
            # 敌人攻击玩家
            if enemy.is_alive() and pygame.sprite.collide_rect(self.player, enemy):
                self.player.take_damage(enemy.damage)
                
        # 更新Boss
        if self.boss and self.boss.is_alive():
            self.boss.update(self.player, self.platforms, self.boss_projectiles)
            # Boss攻击玩家
            if pygame.sprite.collide_rect(self.player, self.boss):
                self.player.take_damage(self.boss.damage)
                
        # 更新箭矢
        self.arrows.update(self.platforms)
        
        # 箭矢碰撞检测
        for arrow in self.arrows:
            # 箭矢击中敌人
            hit_enemies = pygame.sprite.spritecollide(arrow, self.enemies, False)
            for enemy in hit_enemies:
                if enemy.is_alive():
                    enemy.take_damage(arrow.damage)
                    arrow.kill()
                    if not enemy.is_alive():
                        self.game_state.add_score(100)
                        self.show_message("击杀敌人! +100分")
                        
            # 箭矢击中Boss
            if self.boss and self.boss.is_alive():
                if pygame.sprite.collide_rect(arrow, self.boss):
                    self.boss.take_damage(arrow.damage)
                    arrow.kill()
                    if not self.boss.is_alive():
                        self.game_state.add_score(500)
                        self.show_message("Boss已击败! +500分")
                        
        # 更新Boss投射物
        self.boss_projectiles.update()
        
        # Boss投射物碰撞检测
        for projectile in self.boss_projectiles:
            if pygame.sprite.collide_rect(self.player, projectile):
                self.player.take_damage(projectile.damage)
                projectile.kill()
                
        # 更新金币
        self.coins.update()
        
        # 金币碰撞检测
        collected_coins = pygame.sprite.spritecollide(self.player, self.coins, True)
        for coin in collected_coins:
            self.player.add_coins(COIN_VALUE)
            self.game_state.add_coins(COIN_VALUE)
            self.game_state.add_score(50)
            
        # 更新目标点
        if self.goal:
            self.goal.update()
            
        # 目标点碰撞检测（进入下一关）
        if self.goal and pygame.sprite.collide_rect(self.player, self.goal):
            # 如果有Boss且Boss未死，不能进入下一关
            if self.boss and self.boss.is_alive():
                self.show_message("先击败Boss!")
            else:
                if self.level_manager.next_level():
                    self.load_level(self.level_manager.current_level)
                else:
                    self.game_state.set_state("victory")
                    
        # 陷阱碰撞检测
        for trap in self.traps:
            if pygame.sprite.collide_rect(self.player, trap):
                self.player.take_damage(trap.get_damage())
                
        # 检查玩家是否死亡
        if not self.player.is_alive():
            self.game_state.set_state("game_over")
            
    def handle_input(self):
        """处理输入"""
        # 左右移动
        self.player.velocity_x = 0
        if self.keys_pressed.get(pygame.K_LEFT) or self.keys_pressed.get(pygame.K_a):
            self.player.velocity_x = -PLAYER_SPEED
            self.player.facing_right = False
        if self.keys_pressed.get(pygame.K_RIGHT) or self.keys_pressed.get(pygame.K_d):
            self.player.velocity_x = PLAYER_SPEED
            self.player.facing_right = True
            
    def draw(self, surface):
        """绘制游戏"""
        # 绘制背景
        surface.blit(background, (0, 0))
        
        # 绘制精灵
        self.all_sprites.draw(surface)
        self.arrows.draw(surface)
        self.boss_projectiles.draw(surface)
        
        # 绘制血条
        if self.player:
            self.player.draw_health_bar(surface)
            self.player.draw_charge_bar(surface)
            
        for enemy in self.enemies:
            enemy.draw_health_bar(surface)
            
        if self.boss and self.boss.is_alive():
            self.boss.draw_health_bar(surface)
            
        # 绘制UI
        self.draw_ui(surface)
        
        # 绘制消息
        if self.message_timer > 0:
            self.draw_message(surface)
            
    def draw_ui(self, surface):
        """绘制UI"""
        # 绘制玩家信息
        if self.player:
            # 血量
            health_text = small_font.render(f"血量: {self.player.health}/{self.player.max_health}", True, RED)
            surface.blit(health_text, (10, 10))
            
            # 金币
            coins_text = small_font.render(f"金币: {self.player.coins}", True, YELLOW)
            surface.blit(coins_text, (10, 40))
            
        # 分数
        score_text = small_font.render(f"分数: {self.game_state.score}", True, WHITE)
        surface.blit(score_text, (10, 70))
        
        # 关卡信息
        level_info = self.level_manager.get_level_info()
        level_text = small_font.render(f"关卡: {level_info['current_level']}/{level_info['total_levels']}", True, WHITE)
        surface.blit(level_text, (SCREEN_WIDTH - 120, 10))
        
    def draw_message(self, surface):
        """绘制消息"""
        text = font.render(self.message, True, WHITE)
        text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
        
        # 绘制背景框
        bg_rect = text_rect.inflate(20, 10)
        pygame.draw.rect(surface, BLACK, bg_rect)
        pygame.draw.rect(surface, GRAY, bg_rect, 2)
        
        surface.blit(text, text_rect)
        
    def draw_menu(self, surface):
        """绘制菜单"""
        # 标题
        title = title_font.render("弓箭手冒险", True, GOLD)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 200))
        surface.blit(title, title_rect)
        
        # 开始游戏
        start_text = font.render("按 空格键 开始游戏", True, WHITE)
        start_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, 400))
        surface.blit(start_text, start_rect)
        
        # 操作说明
        instructions = [
            "操作说明:",
            "← → 或 A D - 移动",
            "↑ 或 W 或 空格 - 跳跃",
            "鼠标左键 - 蓄力射箭",
            "ESC - 暂停"
        ]
        
        for i, instruction in enumerate(instructions):
            text = small_font.render(instruction, True, WHITE)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, 480 + i * 30))
            surface.blit(text, text_rect)
            
    def draw_paused(self, surface):
        """绘制暂停界面"""
        # 暂停文字
        pause_text = title_font.render("游戏暂停", True, WHITE)
        pause_rect = pause_text.get_rect(center=(SCREEN_WIDTH // 2, 300))
        surface.blit(pause_text, pause_rect)
        
        # 继续游戏
        continue_text = font.render("按 空格键 继续游戏", True, WHITE)
        continue_rect = continue_text.get_rect(center=(SCREEN_WIDTH // 2, 400))
        surface.blit(continue_text, continue_rect)
        
        # 返回主菜单
        menu_text = small_font.render("按 M 返回主菜单", True, WHITE)
        menu_rect = menu_text.get_rect(center=(SCREEN_WIDTH // 2, 450))
        surface.blit(menu_text, menu_rect)
        
    def draw_game_over(self, surface):
        """绘制游戏结束界面"""
        # 游戏结束
        game_over_text = title_font.render("游戏结束", True, RED)
        game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
        surface.blit(game_over_text, game_over_rect)
        
        # 分数
        score_text = font.render(f"最终分数: {self.game_state.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 350))
        surface.blit(score_text, score_rect)
        
        # 重新开始
        restart_text = font.render("按 空格键 重新开始", True, WHITE)
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, 450))
        surface.blit(restart_text, restart_rect)
        
    def draw_victory(self, surface):
        """绘制胜利界面"""
        # 胜利
        victory_text = title_font.render("恭喜通关!", True, GOLD)
        victory_rect = victory_text.get_rect(center=(SCREEN_WIDTH // 2, 250))
        surface.blit(victory_text, victory_rect)
        
        # 分数
        score_text = font.render(f"最终分数: {self.game_state.score}", True, WHITE)
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH // 2, 350))
        surface.blit(score_text, score_rect)
        
        # 金币
        coins_text = small_font.render(f"收集金币: {self.game_state.coins}", True, YELLOW)
        coins_rect = coins_text.get_rect(center=(SCREEN_WIDTH // 2, 400))
        surface.blit(coins_text, coins_rect)
        
        # 重玩
        replay_text = font.render("按 空格键 再玩一次", True, WHITE)
        replay_rect = replay_text.get_rect(center=(SCREEN_WIDTH // 2, 480))
        surface.blit(replay_text, replay_rect)
        
    def run(self):
        """运行游戏"""
        running = True
        while running:
            # 事件处理
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    
                elif event.type == pygame.KEYDOWN:
                    self.keys_pressed[event.key] = True
                    
                    # 空格键处理
                    if event.key == pygame.K_SPACE:
                        state = self.game_state.get_state()
                        if state == "menu":
                            self.start_game()
                        elif state == "playing":
                            self.player.jump()
                        elif state == "paused":
                            self.game_state.set_state("playing")
                        elif state == "game_over" or state == "victory":
                            self.start_game()
                            
                    # 跳跃
                    elif event.key == pygame.K_UP or event.key == pygame.K_w:
                        if self.game_state.get_state() == "playing":
                            self.player.jump()
                            
                    # 暂停
                    elif event.key == pygame.K_ESCAPE:
                        if self.game_state.get_state() == "playing":
                            self.game_state.set_state("paused")
                        elif self.game_state.get_state() == "paused":
                            self.game_state.set_state("playing")
                            
                    # 返回主菜单
                    elif event.key == pygame.K_m:
                        if self.game_state.get_state() == "paused":
                            self.game_state.set_state("menu")
                            
                elif event.type == pygame.KEYUP:
                    self.keys_pressed[event.key] = False
                    
                # 鼠标事件（蓄力射箭）
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and self.game_state.get_state() == "playing":
                        self.player.start_charge()
                        
                elif event.type == pygame.MOUSEBUTTONUP:
                    if event.button == 1 and self.game_state.get_state() == "playing":
                        speed, direction, angle, charge = self.player.release_arrow()
                        if speed:
                            # 创建箭矢
                            arrow_x = self.player.rect.right if self.player.facing_right else self.player.rect.left
                            arrow_y = self.player.rect.centery - 10
                            arrow = Arrow(arrow_x, arrow_y, speed, direction, angle, charge)
                            self.arrows.add(arrow)
                            
            # 更新游戏
            self.update()
            
            # 绘制
            screen.fill(BLACK)
            
            state = self.game_state.get_state()
            if state == "menu":
                screen.blit(background, (0, 0))
                self.draw_menu(screen)
            elif state == "playing":
                self.draw(screen)
            elif state == "paused":
                self.draw(screen)
                self.draw_paused(screen)
            elif state == "game_over":
                screen.blit(background, (0, 0))
                self.draw_game_over(screen)
            elif state == "victory":
                screen.blit(background, (0, 0))
                self.draw_victory(screen)
                
            # 更新显示
            pygame.display.flip()
            
            # 控制帧率
            clock.tick(FPS)
            
        # 退出
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    game = Game()
    game.run()
