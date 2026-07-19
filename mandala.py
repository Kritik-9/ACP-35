import math
import pygame

pygame.init()

WIDTH, HEIGHT = 800, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Static Geometric Mandala")

CENTER_X, CENTER_Y = WIDTH // 2, HEIGHT // 2
BG_COLOR = (15, 15, 22)  # Very dark indigo

COLORS = [
    (255, 65, 54),   # Bright Red
    (255, 133, 27),  # Orange
    (255, 220, 0),   # Yellow
    (46, 204, 64),   # Green
    (0, 116, 217),   # Blue
    (177, 13, 201)   # Purple
]

def get_rotated_points(cx, cy, points, angle_degrees):
    angle_rad = math.radians(angle_degrees)
    cos_a = math.cos(angle_rad)
    sin_a = math.sin(angle_rad)
    
    rotated = []
    for x, y in points:
        rx = cx + (x * cos_a - y * sin_a)
        ry = cy + (x * sin_a + y * cos_a)
        rotated.append((rx, ry))
    return rotated

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(BG_COLOR)

    for angle in range(0, 360, 15):
        
        tri_pts = [(0, -320), (-35, -240), (35, -240)]
        pygame.draw.polygon(screen, COLORS[0], get_rotated_points(CENTER_X, CENTER_Y, tri_pts, angle), 1)

        rect_pts = [(-220, -15), (220, -15), (220, 15), (-220, 15)]
        pygame.draw.polygon(screen, COLORS[1], get_rotated_points(CENTER_X, CENTER_Y, rect_pts, angle + 7.5), 1)

        sq_large = [(-160, -160), (160, -160), (160, 160), (-160, 160)]
        pygame.draw.polygon(screen, COLORS[2], get_rotated_points(CENTER_X, CENTER_Y, sq_large, angle), 1)

        sq_med = [(-100, -100), (100, -100), (100, 100), (-100, 100)]
        pygame.draw.polygon(screen, COLORS[3], get_rotated_points(CENTER_X, CENTER_Y, sq_med, angle + 5), 1)

        sq_small = [(-50, -50), (50, -50), (50, 50), (-50, 50)]
        pygame.draw.polygon(screen, COLORS[4], get_rotated_points(CENTER_X, CENTER_Y, sq_small, angle), 1)

        sq_tiny = [(-15, -15), (15, -15), (15, 15), (-15, 15)]
        pygame.draw.polygon(screen, COLORS[5], get_rotated_points(CENTER_X, CENTER_Y, sq_tiny, angle + 10), 1)

    pygame.display.flip()
pygame.quit()