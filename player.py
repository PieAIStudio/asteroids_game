import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS, PLAYER_SHOOT_COOLDOWN, PLAYER_SPEED, PLAYER_TURN_SPEED, PLAYER_SHOOT_SPEED
from shot import Shot

class Player(CircleShape):
    def __init__(self, x, y):
        super().__init__(x, y, PLAYER_RADIUS)
        self.rotation = 0
        self.timer = 0


    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]

    def draw(self, screen):
        pygame.draw.polygon(screen, (255, 255, 255), self.triangle(), 2)

    def rotate(self, dt):
        self.rotation += PLAYER_TURN_SPEED * dt

    def update(self, dt):
        keys = pygame.key.get_pressed()
        
        # ===== 任务 5.1：处理 A 键（逆时针旋转） =====
        # 【逻辑】如果 A 键被按下，调用 rotate() 传入负值使其逆时针旋转
        if keys[pygame.K_a]:
            self.rotate(-dt)
        
        # ===== 任务 5.2：处理 D 键（顺时针旋转） =====
        # 【逻辑】如果 D 键被按下，调用 rotate() 传入正值使其顺时针旋转
        if keys[pygame.K_d]:
            self.rotate(dt)
        
        # ===== 任务 5.3：处理 W 键（前进） =====
        # 【逻辑】如果 W 键被按下，调用 move() 使玩家向前移动
        if keys[pygame.K_w]:
            self.move(dt)
        
        # ===== 任务 5.4：处理 S 键（后退） =====
        # 【逻辑】如果 S 键被按下，调用 move() 传入负值所以你的意思是使玩家向后移动
        if keys[pygame.K_s]:
            self.move(-dt)
        
        # ===== 任务 5.5：处理空格键（射击） =====
        # 【逻辑】如果空格键被按下，调用 shoot() 创建一颗子弹
        if keys[pygame.K_SPACE] and self.timer <= 0:
            self.shoot()

    def move(self, dt):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        self.position += forward * PLAYER_SPEED * dt

    # ===== 任务 4：定义 shoot() 方法 =====
    # 【逻辑】当玩家按下空格键时，在玩家位置创建一颗子弹
    #        并设置其速度指向玩家面对的方向
    def shoot(self):

        # ===== 任务 4.1：在玩家位置创建子弹 =====
        # 【说明】Shot 的构造函数接收 x, y 坐标
        #        self.position 是一个 Vector2，包含 x 和 y
        #        self.position.x 和 self.position.y 分别获取 x 和 y 坐标
        shot = Shot(self.position.x, self.position.y)
        
        # ===== 任务 4.2：计算子弹速度方向 =====
        # 【逻辑】子弹应该沿着玩家面对的方向飞行
        #        1. 从向上的基准向量开始 (0, 1)
        #        2. 旋转该向量以匹配玩家的旋转角度
        #        3. 乘以射击速度使子弹移动更快
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        shot.velocity = forward * PLAYER_SHOOT_SPEED
        
        # ===== 任务 4.3：子弹会自动加入 containers 中的 Group =====
        # 【说明】子弹创建时，CircleShape.__init__() 会检查 Shot.containers
        #        然后自动把这个子弹实例加入相应的 Group
        #        （这和 Player、Asteroid 的机制完全一样）

        self.timer = PLAYER_SHOOT_COOLDOWN