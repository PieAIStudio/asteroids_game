import pygame
from circleshape import CircleShape
from constants import SHOT_RADIUS


# ===== 任务 1：创建 Shot 类 =====
# 【逻辑】Shot 是子弹，它需要：
#        1. 继承 CircleShape（为了使用位置、半径、速度属性和碰撞检测代码）
#        2. 实现 draw() 方法（在屏幕上画出来）
#        3. 实现 update() 方法（每帧移动）
class Shot(CircleShape):
    # ===== 任务 1.1：构造函数 =====
    # 【逻辑】初始化子弹对象
    #        - x, y: 子弹的起始位置（通常是 player 的位置）
    #        - 调用父类构造函数，传入位置和半径
    def __init__(self, x, y):
        # 调用父类 CircleShape 的构造函数
        # 参数：x 坐标, y 坐标, SHOT_RADIUS（子弹半径）
        super().__init__(x, y, SHOT_RADIUS)

    # ===== 任务 1.2：draw() 方法 =====
    # 【逻辑】在屏幕上绘制子弹
    #        - 使用 pygame.draw.circle 画一个圆形
    #        - 位置：self.position（从父类继承）
    #        - 半径：self.radius（从父类继承）
    #        - 颜色：白色 (255, 255, 255)
    #        - width: 2（边框宽度）
    def draw(self, screen):
        pygame.draw.circle(
            screen,              # 目标屏幕
            (255, 255, 255),     # 颜色：白色
            self.position,       # 圆心位置（从父类继承）
            self.radius,         # 圆的半径（从父类继承）
            2                    # 边框宽度
        )

    # ===== 任务 1.3：update() 方法 =====
    # 【逻辑】每一帧更新子弹的位置，让它匀速运动
    #        公式：新位置 = 旧位置 + 速度 × 时间差
    #        这样就能让子弹以恒定速度直线运动
    def update(self, dt):
        # dt 是时间差（秒），self.velocity 从父类继承
        # 每帧移动：位置 += 速度 × 时间差
        self.position += self.velocity * dt
