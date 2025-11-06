import pygame
import random
import sys
import math
pygame.init()
FPS = 60  
BG_COLOR = (20, 20, 40)  
TEXT_COLOR = (100, 200, 255)
HEART_COLOR = (255, 80, 100) 
LIGHT_COLOR = (150, 220, 255) 
SECOND_HEART_COLOR = (255, 150, 200)
info = pygame.display.Info() 
WIDTH, HEIGHT = info.current_w, info.current_h  
screen = pygame.display.set_mode((WIDTH, HEIGHT), pygame.FULLSCREEN | pygame.SRCALPHA)
pygame.display.set_caption("爱心表白动画")
clock = pygame.time.Clock()
try:
    font = pygame.font.Font("simhei.ttf", 30)
    font_en = pygame.font.Font("arial.ttf", 25)
except:
    try:
        font = pygame.font.SysFont("Microsoft YaHei", 30)
        font_en = pygame.font.SysFont("Arial", 25)
    except:
        font = pygame.font.SysFont(None, 40)
        font_en = pygame.font.SysFont(None, 35)
class TextElement:
    def __init__(self):
        self.texts = [
            ("我喜欢你", font),
            ("I love you", font_en),
            ("遇到你 超开心", font),
            ("和我在一起吧", font),
            ("你是我的偏爱", font),
            ("My only love", font_en),
            ("余生请多指教", font),
            ("喜欢你呀", font),
            ("Love forever", font_en),
            ("满心都是你", font)
        ]
        self.text, self.font = random.choice(self.texts)
        edge = random.choice(['top', 'bottom', 'left', 'right'])
        if edge == 'top':
            self.x = random.randint(0, WIDTH)
            self.y = random.randint(-100, -20)
        elif edge == 'bottom':
            self.x = random.randint(0, WIDTH)
            self.y = random.randint(HEIGHT + 20, HEIGHT + 100)
        elif edge == 'left':
            self.x = random.randint(-100, -20)
            self.y = random.randint(0, HEIGHT)
        else:  # right
            self.x = random.randint(WIDTH + 20, WIDTH + 100)
            self.y = random.randint(0, HEIGHT)
        self.speed_x = random.uniform(-1.5, 1.5)
        self.speed_y = random.uniform(-1.5, 1.5)
        while abs(self.speed_x) < 0.3 and abs(self.speed_y) < 0.3:
            self.speed_x = random.uniform(-1.5, 1.5)
            self.speed_y = random.uniform(-1.5, 1.5)
        self.alpha = random.randint(150, 255)
        self.angle = random.randint(-15, 15)
        self.base_scale = random.uniform(0.8, 1.2)
        self.scale = self.base_scale
        self.scale_speed = random.uniform(-0.005, 0.005)
    def update(self):
        self.x += self.speed_x
        self.y += self.speed_y
        if self.x < -100 or self.x > WIDTH + 100:
            self.speed_x *= -1
        if self.y < -100 or self.y > HEIGHT + 100:
            self.speed_y *= -1
        self.alpha += random.randint(-2, 2)
        self.alpha = max(100, min(255, self.alpha))
        self.scale += self.scale_speed
        if self.scale < self.base_scale * 0.8 or self.scale > self.base_scale * 1.2:
            self.scale_speed *= -1
    def draw(self, surface):
        text_surf = self.font.render(self.text, True, TEXT_COLOR)
        scaled_surf = pygame.transform.smoothscale(
            text_surf, 
            (int(text_surf.get_width() * self.scale), 
             int(text_surf.get_height() * self.scale))
        )
        rotated_surf = pygame.transform.rotate(scaled_surf, self.angle)
        rotated_surf.set_alpha(self.alpha)
        glow_surf = self.font.render(self.text, True, LIGHT_COLOR)
        glow_scaled = pygame.transform.smoothscale(
            glow_surf, 
            (int(glow_surf.get_width() * self.scale * 1.1), 
             int(glow_surf.get_height() * self.scale * 1.1))
        )
        glow_rotated = pygame.transform.rotate(glow_scaled, self.angle)
        glow_rotated.set_alpha(self.alpha // 3)
        glow_rect = glow_rotated.get_rect(center=rotated_surf.get_rect(center=(self.x, self.y)).center)
        surface.blit(glow_rotated, glow_rect.topleft)
        text_rect = rotated_surf.get_rect(center=(self.x, self.y))
        surface.blit(rotated_surf, text_rect.topleft)
class HeartElement:
    def __init__(self, x=None, y=None):
        self.x = x if x is not None else random.randint(50, WIDTH - 50)
        self.y = y if y is not None else random.randint(-100, -50)
        self.base_size = random.randint(15, 40)
        self.size = self.base_size
        self.speed_y = random.uniform(0.8, 2.5)  
        self.speed_x = random.uniform(-0.5, 0.5)  
        self.alpha = random.randint(120, 220)
        self.color = random.choice([HEART_COLOR, SECOND_HEART_COLOR])
        self.scale_speed = random.uniform(-0.01, 0.01)
        self.angle = random.randint(-5, 5)
        self.angle_speed = random.uniform(-0.1, 0.1)
    def get_heart_points(self):
        """生成标准的爱心形状坐标"""
        points = []
        scale = self.size / 20 
        for t in range(0, 360, 5):
            rad = math.radians(t)
            x = 16 * math.sin(rad)**3
            y = 13 * math.cos(rad) - 5 * math.cos(2*rad) - 2 * math.cos(3*rad) - math.cos(4*rad)
            points.append((self.x + x * scale, self.y - y * scale))
        return points
    def update(self):
        self.y += self.speed_y
        self.x += self.speed_x
        if self.y > HEIGHT + 50:
            self.y = random.randint(-100, -50)
            self.x = random.randint(50, WIDTH - 50)
            self.alpha = random.randint(120, 220)
        self.alpha += random.randint(-1, 1)
        self.alpha = max(80, min(255, self.alpha))
        self.size += self.scale_speed
        if self.size < self.base_size * 0.7 or self.size > self.base_size * 1.3:
            self.scale_speed *= -1
        self.angle += self.angle_speed
        if self.angle < -10 or self.angle > 10:
            self.angle_speed *= -1
    def draw(self, surface):
        points = self.get_heart_points()
        if not points:
            return
        glow_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        glow_color = (*LIGHT_COLOR, self.alpha // 4)
        pygame.draw.polygon(glow_surf, glow_color, [(p[0] - self.x + self.size, p[1] - self.y + self.size) for p in points])
        surface.blit(glow_surf, (self.x - self.size, self.y - self.size))
        heart_surf = pygame.Surface((self.size * 2, self.size * 2), pygame.SRCALPHA)
        heart_color = (*self.color, self.alpha)
        pygame.draw.polygon(heart_surf, heart_color, [(p[0] - self.x + self.size, p[1] - self.y + self.size) for p in points])
        surface.blit(heart_surf, (self.x - self.size, self.y - self.size))
        center_x = self.x
        center_y = self.y - self.size * 0.3
        highlight_radius = max(2, self.size // 8)
        highlight_color = (*LIGHT_COLOR, self.alpha // 2)
        pygame.draw.circle(surface, highlight_color, (int(center_x), int(center_y)), highlight_radius)
class GradientBackground:
    def __init__(self):
        self.surf = pygame.Surface((WIDTH, HEIGHT))
        self.color1 = BG_COLOR
        self.color2 = (30, 30, 60)
    def draw(self, surface):
        for y in range(HEIGHT):
            ratio = y / HEIGHT
            r = int(self.color1[0] * (1 - ratio) + self.color2[0] * ratio)
            g = int(self.color1[1] * (1 - ratio) + self.color2[1] * ratio)
            b = int(self.color1[2] * (1 - ratio) + self.color2[2] * ratio)
            pygame.draw.line(self.surf, (r, g, b), (0, y), (WIDTH, y))
        surface.blit(self.surf, (0, 0))
text_elements = [TextElement() for _ in range(15)]  
heart_elements = [HeartElement() for _ in range(15)]
gradient_bg = GradientBackground()
mouse_heart_timer = 0
MOUSE_HEART_INTERVAL = 30
running = True
while running:
    clock.tick(FPS)
    gradient_bg.draw(screen)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:  
                running = False
    mouse_x, mouse_y = pygame.mouse.get_pos()
    mouse_heart_timer += 1
    if mouse_heart_timer >= MOUSE_HEART_INTERVAL:
        heart_elements.append(HeartElement(mouse_x, mouse_y))
        mouse_heart_timer = 0
        if len(heart_elements) > 30:
            heart_elements.pop(0)
    for elem in text_elements:
        elem.update()
        elem.draw(screen)
    for elem in heart_elements:
        elem.update()
        elem.draw(screen)
    pygame.display.flip()
pygame.quit()
sys.exit()
