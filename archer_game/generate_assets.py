# -*- coding: utf-8 -*-
"""
游戏素材生成脚本
使用Pillow库生成所有需要的PNG图像
"""

from PIL import Image, ImageDraw, ImageFont
import os
import math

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
DARK_RED = (139, 0, 0)
GOLD = (255, 215, 0)
LIGHT_GRAY = (192, 192, 192)
PEACH = (255, 218, 185)
DARK_GREEN = (0, 100, 0)
SKY_BLUE = (135, 206, 235)

# 确保素材目录存在
ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)


def generate_player():
    """生成玩家（弓箭手）图像"""
    width, height = 100, 140
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 身体
    draw.rectangle([20, 40, 80, 120], fill=BLUE, outline=DARK_GRAY)
    
    # 头
    draw.ellipse([25, 10, 75, 60], fill=PEACH, outline=DARK_GRAY)
    
    # 眼睛
    draw.ellipse([45, 30, 55, 40], fill=WHITE, outline=BLACK)
    draw.ellipse([50, 33, 55, 38], fill=BLACK)
    
    # 头发
    draw.ellipse([25, 10, 75, 35], fill=BROWN, outline=DARK_GRAY)
    
    # 手臂（持弓）
    draw.rectangle([70, 50, 95, 65], fill=PEACH, outline=DARK_GRAY)
    
    # 弓
    # 弓身（弧线）
    for angle in range(30, 151, 2):
        rad = math.radians(angle)
        x = 80 + 30 * math.cos(rad)
        y = 55 - 25 * math.sin(rad)
        draw.ellipse([x-2, y-2, x+2, y+2], fill=BROWN, outline=BROWN)
    
    # 弓弦
    draw.line([(95, 30), (95, 80)], fill=LIGHT_GRAY, width=2)
    
    # 腿
    draw.rectangle([30, 120, 45, 140], fill=BROWN, outline=DARK_GRAY)
    draw.rectangle([55, 120, 70, 140], fill=BROWN, outline=DARK_GRAY)
    
    # 靴子
    draw.rectangle([28, 135, 47, 140], fill=BLACK)
    draw.rectangle([53, 135, 72, 140], fill=BLACK)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "player.png"))
    print("已生成: player.png")


def generate_enemy():
    """生成敌人图像"""
    width, height = 80, 100
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 身体
    draw.rectangle([10, 30, 70, 90], fill=PURPLE, outline=DARK_GRAY)
    
    # 头
    draw.ellipse([10, 5, 70, 55], fill=PURPLE, outline=DARK_GRAY)
    
    # 眼睛（凶狠的红色眼睛）
    draw.ellipse([20, 25, 35, 40], fill=RED, outline=BLACK)
    draw.ellipse([45, 25, 60, 40], fill=RED, outline=BLACK)
    
    # 眼睛高光
    draw.ellipse([25, 28, 30, 33], fill=YELLOW)
    draw.ellipse([50, 28, 55, 33], fill=YELLOW)
    
    # 嘴（獠牙）
    draw.rectangle([25, 45, 55, 55], fill=BLACK)
    # 獠牙
    draw.polygon([(28, 45), (28, 55), (33, 50)], fill=WHITE)
    draw.polygon([(47, 45), (47, 55), (52, 50)], fill=WHITE)
    
    # 手臂
    draw.rectangle([0, 40, 10, 70], fill=PURPLE, outline=DARK_GRAY)
    draw.rectangle([70, 40, 80, 70], fill=PURPLE, outline=DARK_GRAY)
    
    # 爪子
    draw.polygon([(0, 65), (0, 75), (10, 70)], fill=GRAY)
    draw.polygon([(80, 65), (80, 75), (70, 70)], fill=GRAY)
    
    # 腿
    draw.rectangle([20, 85, 35, 100], fill=PURPLE, outline=DARK_GRAY)
    draw.rectangle([45, 85, 60, 100], fill=PURPLE, outline=DARK_GRAY)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "enemy.png"))
    print("已生成: enemy.png")


def generate_arrow():
    """生成箭矢图像"""
    width, height = 60, 16
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 箭杆
    draw.rectangle([0, 6, 50, 10], fill=BROWN, outline=DARK_GRAY)
    
    # 箭头
    draw.polygon([(50, 4), (60, 8), (50, 12)], fill=GRAY, outline=BLACK)
    
    # 箭头高光
    draw.polygon([(52, 6), (56, 8), (52, 10)], fill=LIGHT_GRAY)
    
    # 箭羽
    draw.rectangle([0, 5, 8, 7], fill=RED)
    draw.rectangle([0, 9, 8, 11], fill=RED)
    draw.rectangle([2, 4, 5, 12], fill=WHITE)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "arrow.png"))
    print("已生成: arrow.png")


def generate_platform():
    """生成平台图像"""
    width, height = 200, 40
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 平台主体
    draw.rectangle([0, 0, width, height], fill=BROWN, outline=DARK_GRAY)
    
    # 顶部草地
    draw.rectangle([0, 0, width, 10], fill=GREEN, outline=DARK_GREEN)
    
    # 草地细节
    for i in range(0, width, 5):
        if i % 10 == 0:
            draw.line([(i, 0), (i, 8)], fill=DARK_GREEN, width=1)
        else:
            draw.line([(i, 0), (i, 6)], fill=LIGHT_GRAY, width=1)
    
    # 泥土纹理
    for i in range(0, width, 20):
        draw.line([(i, 10), (i, height)], fill=DARK_GRAY, width=2)
    for j in range(10, height, 10):
        draw.line([(0, j), (width, j)], fill=DARK_GRAY, width=1)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "platform.png"))
    print("已生成: platform.png")


def generate_coin():
    """生成金币图像"""
    width, height = 50, 50
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 金币外圆
    draw.ellipse([2, 2, 48, 48], fill=GOLD, outline=ORANGE)
    draw.ellipse([5, 5, 45, 45], fill=YELLOW, outline=GOLD)
    
    # 金币内圆
    draw.ellipse([12, 12, 38, 38], fill=GOLD, outline=YELLOW)
    
    # 金币符号（$）
    # 竖线
    draw.rectangle([23, 15, 27, 35], fill=ORANGE, outline=DARK_GRAY)
    # 上横线
    draw.rectangle([18, 18, 32, 22], fill=ORANGE, outline=DARK_GRAY)
    # 下横线
    draw.rectangle([18, 28, 32, 32], fill=ORANGE, outline=DARK_GRAY)
    
    # 高光
    draw.ellipse([10, 10, 20, 20], fill=(255, 255, 200, 128))
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "coin.png"))
    print("已生成: coin.png")


def generate_trap():
    """生成陷阱图像（尖刺）"""
    width, height = 100, 20
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    spike_count = 5
    spike_width = width // spike_count
    
    for i in range(spike_count):
        x = i * spike_width
        # 尖刺三角形
        draw.polygon([
            (x, height),
            (x + spike_width // 2, 0),
            (x + spike_width, height)
        ], fill=GRAY, outline=BLACK)
        
        # 尖刺高光
        draw.polygon([
            (x + spike_width // 2, 5),
            (x + spike_width // 4, 15),
            (x + 3 * spike_width // 4, 15)
        ], fill=LIGHT_GRAY)
        
        # 尖刺阴影
        draw.polygon([
            (x + spike_width // 2, 8),
            (x + 3 * spike_width // 4, 18),
            (x + spike_width - 2, height)
        ], fill=DARK_GRAY)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "trap.png"))
    print("已生成: trap.png")


def generate_boss():
    """生成Boss图像"""
    width, height = 200, 240
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 身体（巨大的恶魔形态）
    draw.rectangle([20, 60, 180, 220], fill=DARK_RED, outline=BLACK)
    
    # 头
    draw.ellipse([30, 10, 170, 110], fill=DARK_RED, outline=BLACK)
    
    # 角
    draw.polygon([(50, 30), (20, -20), (70, 20)], fill=GRAY, outline=BLACK)
    draw.polygon([(150, 30), (180, -20), (130, 20)], fill=GRAY, outline=BLACK)
    
    # 角高光
    draw.polygon([(45, 25), (30, -10), (55, 20)], fill=LIGHT_GRAY)
    draw.polygon([(155, 25), (170, -10), (145, 20)], fill=LIGHT_GRAY)
    
    # 眼睛（发光的红色眼睛）
    # 左眼
    draw.ellipse([50, 50, 80, 80], fill=BLACK, outline=BLACK)
    draw.ellipse([55, 55, 75, 75], fill=RED, outline=ORANGE)
    draw.ellipse([62, 62, 68, 68], fill=YELLOW)
    
    # 右眼
    draw.ellipse([120, 50, 150, 80], fill=BLACK, outline=BLACK)
    draw.ellipse([125, 55, 145, 75], fill=RED, outline=ORANGE)
    draw.ellipse([132, 62, 138, 68], fill=YELLOW)
    
    # 眉骨
    draw.rectangle([45, 40, 85, 50], fill=DARK_RED, outline=BLACK)
    draw.rectangle([115, 40, 155, 50], fill=DARK_RED, outline=BLACK)
    
    # 嘴（獠牙）
    draw.rectangle([70, 85, 130, 105], fill=BLACK, outline=BLACK)
    # 獠牙
    draw.polygon([(75, 85), (75, 100), (82, 92)], fill=WHITE)
    draw.polygon([(125, 85), (125, 100), (118, 92)], fill=WHITE)
    
    # 手臂（巨大的爪子）
    draw.rectangle([0, 80, 20, 180], fill=DARK_RED, outline=BLACK)
    draw.rectangle([180, 80, 200, 180], fill=DARK_RED, outline=BLACK)
    
    # 爪子
    # 左手
    draw.polygon([(0, 170), (0, 210), (20, 185)], fill=GRAY, outline=BLACK)
    draw.polygon([(5, 175), (5, 200), (15, 187)], fill=LIGHT_GRAY)
    
    # 右手
    draw.polygon([(200, 170), (200, 210), (180, 185)], fill=GRAY, outline=BLACK)
    draw.polygon([(195, 175), (195, 200), (185, 187)], fill=LIGHT_GRAY)
    
    # 腿
    draw.rectangle([40, 210, 80, 240], fill=DARK_RED, outline=BLACK)
    draw.rectangle([120, 210, 160, 240], fill=DARK_RED, outline=BLACK)
    
    # 装饰（腰带）
    draw.rectangle([20, 130, 180, 150], fill=BLACK, outline=GOLD)
    draw.rectangle([85, 130, 115, 150], fill=GOLD, outline=ORANGE)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "boss.png"))
    print("已生成: boss.png")


def generate_boss_projectile():
    """生成Boss投射物图像（火球）"""
    width, height = 40, 40
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 外焰
    draw.ellipse([0, 0, 40, 40], fill=RED, outline=ORANGE)
    
    # 中焰
    draw.ellipse([5, 5, 35, 35], fill=ORANGE, outline=YELLOW)
    
    # 内焰
    draw.ellipse([12, 12, 28, 28], fill=YELLOW, outline=WHITE)
    
    # 核心
    draw.ellipse([16, 16, 24, 24], fill=WHITE)
    
    # 火焰特效（小火苗）
    for i in range(8):
        angle = math.radians(i * 45)
        x = 20 + 15 * math.cos(angle)
        y = 20 + 15 * math.sin(angle)
        size = 3 + (i % 3)
        draw.ellipse([x-size, y-size, x+size, y+size], fill=YELLOW)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "boss_projectile.png"))
    print("已生成: boss_projectile.png")


def generate_goal():
    """生成目标点图像（旗帜）"""
    width, height = 100, 120
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 旗杆
    draw.rectangle([10, 0, 20, 120], fill=BROWN, outline=DARK_GRAY)
    
    # 旗杆顶部装饰
    draw.ellipse([8, 0, 22, 10], fill=GOLD, outline=ORANGE)
    
    # 旗帜
    # 红旗
    draw.polygon([
        (20, 10),
        (90, 40),
        (20, 70)
    ], fill=RED, outline=DARK_RED)
    
    # 旗帜边框
    draw.line([(20, 10), (90, 40), (20, 70), (20, 10)], fill=GOLD, width=2)
    
    # 星星装饰
    # 大星星
    star_points = []
    center_x, center_y = 55, 40
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        radius = 15 if i % 2 == 0 else 7
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        star_points.append((x, y))
    draw.polygon(star_points, fill=GOLD, outline=ORANGE)
    
    # 小星星
    small_star_points = []
    center_x, center_y = 35, 30
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        radius = 8 if i % 2 == 0 else 4
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        small_star_points.append((x, y))
    draw.polygon(small_star_points, fill=YELLOW, outline=GOLD)
    
    # 另一颗小星星
    small_star_points2 = []
    center_x, center_y = 35, 50
    for i in range(10):
        angle = math.radians(i * 36 - 90)
        radius = 8 if i % 2 == 0 else 4
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        small_star_points2.append((x, y))
    draw.polygon(small_star_points2, fill=YELLOW, outline=GOLD)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "goal.png"))
    print("已生成: goal.png")


def generate_background():
    """生成背景图像"""
    width, height = 1200, 700
    image = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    draw = ImageDraw.Draw(image)
    
    # 天空渐变
    for y in range(height // 2):
        # 从天空蓝渐变
        r = 135 - y // 8
        g = 206 - y // 8
        b = 235 - y // 8
        color = (max(0, r), max(0, g), max(0, b))
        draw.line([(0, y), (width, y)], fill=color)
    
    # 下半部分天空
    for y in range(height // 2, height - 100):
        color = (100, 150, 180)
        draw.line([(0, y), (width, y)], fill=color)
    
    # 远处的山
    # 第一座山
    draw.polygon([(0, 500), (200, 300), (400, 500)], fill=(100, 150, 100), outline=(80, 120, 80))
    
    # 第二座山
    draw.polygon([(300, 500), (500, 250), (700, 500)], fill=(80, 130, 80), outline=(60, 100, 60))
    
    # 第三座山
    draw.polygon([(600, 500), (850, 280), (1100, 500)], fill=(90, 140, 90), outline=(70, 110, 70))
    
    # 第四座山
    draw.polygon([(950, 500), (1100, 320), (1200, 500)], fill=(85, 135, 85), outline=(65, 105, 65))
    
    # 地面
    draw.rectangle([0, 600, width, 700], fill=BROWN, outline=DARK_GRAY)
    draw.rectangle([0, 600, width, 620], fill=GREEN, outline=DARK_GREEN)
    
    # 草地细节
    for i in range(0, width, 3):
        if i % 15 == 0:
            draw.line([(i, 600), (i, 608)], fill=DARK_GREEN, width=1)
        elif i % 6 == 0:
            draw.line([(i, 600), (i, 605)], fill=LIGHT_GRAY, width=1)
    
    # 云朵
    def draw_cloud(x, y, size):
        # 主云
        draw.ellipse([x, y, x + size, y + size // 2], fill=WHITE)
        # 左云
        draw.ellipse([x - size // 3, y + size // 6, x + size // 3, y + size // 2], fill=WHITE)
        # 右云
        draw.ellipse([x + size // 2, y + size // 6, x + size + size // 3, y + size // 2], fill=WHITE)
        # 上云
        draw.ellipse([x + size // 4, y - size // 6, x + size * 3 // 4, y + size // 3], fill=WHITE)
    
    draw_cloud(100, 80, 80)
    draw_cloud(400, 60, 100)
    draw_cloud(800, 90, 90)
    draw_cloud(1100, 50, 70)
    
    # 太阳
    draw.ellipse([1050, 50, 1120, 120], fill=YELLOW, outline=ORANGE)
    draw.ellipse([1060, 60, 1110, 110], fill=GOLD, outline=YELLOW)
    
    # 太阳光晕
    for i in range(12):
        angle = math.radians(i * 30)
        x1 = 1085 + 40 * math.cos(angle)
        y1 = 85 + 40 * math.sin(angle)
        x2 = 1085 + 60 * math.cos(angle)
        y2 = 85 + 60 * math.sin(angle)
        draw.line([(x1, y1), (x2, y2)], fill=YELLOW, width=3)
    
    # 远处的树
    def draw_tree(x, y):
        # 树干
        draw.rectangle([x + 15, y - 30, x + 25, y], fill=BROWN, outline=DARK_GRAY)
        # 树冠
        draw.ellipse([x, y - 60, x + 40, y - 20], fill=DARK_GREEN, outline=GREEN)
        draw.ellipse([x + 5, y - 70, x + 35, y - 40], fill=GREEN, outline=DARK_GREEN)
    
    draw_tree(50, 600)
    draw_tree(200, 600)
    draw_tree(350, 600)
    draw_tree(500, 600)
    draw_tree(650, 600)
    draw_tree(800, 600)
    draw_tree(950, 600)
    draw_tree(1100, 600)
    
    # 保存
    image.save(os.path.join(ASSETS_DIR, "background.png"))
    print("已生成: background.png")


def main():
    """主函数"""
    print("开始生成游戏素材...")
    print("-" * 40)
    
    generate_player()
    generate_enemy()
    generate_arrow()
    generate_platform()
    generate_coin()
    generate_trap()
    generate_boss()
    generate_boss_projectile()
    generate_goal()
    generate_background()
    
    print("-" * 40)
    print("所有素材生成完成!")
    print(f"素材保存在: {os.path.abspath(ASSETS_DIR)}")


if __name__ == "__main__":
    main()
