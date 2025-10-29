import sys
import pygame
from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import ( SCREEN_WIDTH, 
                        SCREEN_HEIGHT, 
                        ASTEROID_MIN_RADIUS, 
                        ASTEROID_KINDS, 
                        ASTEROID_SPAWN_RATE, 
                        ASTEROID_MAX_RADIUS)
from player import Player
from shot import Shot

def main():
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    print(f"ASTEROID_MIN_RADIU: {ASTEROID_MIN_RADIUS}")
    print(f"ASTEROID_KINDS: {ASTEROID_KINDS}")
    print(f"ASTEROID_SPAWN_RATE: {ASTEROID_SPAWN_RATE}")
    print(f"ASTEROID_MAX_RADIUS: {ASTEROID_MAX_RADIUS}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    
    # ===== 任务 2.1：创建所有需要的 Group 对象 =====
    # 【逻辑】Group 就像容器，用来管理游戏对象
    #        - updatable: 每帧需要调用 update() 的对象
    #        - drawable: 每帧需要调用 draw() 画到屏幕的对象
    #        - asteroids: 特别为小行星准备的 Group（用于碰撞检测）
    #        - shots: 专门存放所有子弹的 Group
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    
    # ===== 任务 2.2：为子弹创建 shots Group =====
    # 【逻辑】shots Group 会包含所有玩家射出的子弹
    #        稍后我们可以用这个 Group 来检测子弹与小行星的碰撞
    shots = pygame.sprite.Group()
    
    # ===== 任务 2.3：设置各个类的 containers（容器关联） =====
    # 【逻辑】告诉每个类，创建实例时应该加入哪些 Group
    #        这是一个"预定义"，具体的加入发生在 __init__() 时
    
    # Player 需要被更新和被画
    Player.containers = (updatable, drawable)
    
    # Asteroid 需要被更新、被画，还需要加入 asteroids Group 用于碰撞检测
    Asteroid.containers = (updatable, drawable, asteroids)
    
    # AsteroidField 只需要被更新（因为它的 update() 会创建小行星）
    AsteroidField.containers = (updatable)
    
    # ===== 任务 2.4：为 Shot 类设置 containers =====
    # 【逻辑】Shot 子弹需要：
    #        1. 被更新（updatable）- 因为 update() 会移动子弹
    #        2. 被画（drawable）- 因为 draw() 会画子弹到屏幕
    #        3. 加入 shots Group - 方便后续检测碰撞
    Shot.containers = (updatable, drawable, shots)
    
    # ===== 任务 2.5：创建游戏对象 =====
    # 【逻辑】创建实例时，CircleShape.__init__() 会检查 containers
    #        然后自动把对象加入相应的 Group
    asteroid_field = AsteroidField()
    player1 = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    dt = 0


    
    while True:
        player1.timer -= dt
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))
        
        # ===== 任务 2.6：更新所有需要更新的对象 =====
        # 【逻辑】遍历 updatable Group，调用每个对象的 update() 方法
        #        这包括：玩家、小行星、小行星生成器、子弹
        for sprite in updatable:
            sprite.update(dt)

        
        # ===== 任务 2.7：绘制所有需要画的对象 =====
        # 【逻辑】遍历 drawable Group，调用每个对象的 draw() 方法
        #        这包括：玩家、小行星、子弹
        for sprite in drawable:
            sprite.draw(screen)
        
        # ===== 任务 2.8：检测玩家与小行星的碰撞 =====
        # 【逻辑】遍历 asteroids Group，检查每颗小行星是否与玩家碰撞
        #        如果碰撞，游戏结束
        for sprite in asteroids:
            if sprite.collide(player1):
                print("Game Over")
                sys.exit("Game Over")
        # ===== 新任务：检测子弹与小行星的碰撞 =====
        # 【逻辑】双重循环检查每颗子弹是否与每颗小行星碰撞
        #        如果碰撞，删除双方对象
        for asteroid in asteroids:
            for shot in shots:
                if asteroid.collide(shot):
                    asteroid.split()
                    shot.kill()

        pygame.display.flip()
        # ===== 任务 2.9：计算帧时间差 =====
        # 【逻辑】dt 用于所有运动计算，确保运动速度与帧率无关
        #        milliseconds 是上一帧用时（毫秒）
        #        dt 是上一帧用时（秒），除以 1000 进行转换
        milliseconds = clock.tick(60)
        dt = milliseconds / 1000.0

if __name__ == "__main__":
    main()
