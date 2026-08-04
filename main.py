import pygame
import math

pygame.display.set_caption("2D raycasting")
screen = pygame.display.set_mode((800,600))
clock = pygame.time.Clock()

# constants
running = True
rays = 120
FOV = math.radians(60)
tile_size = 32
speed = 5
world_map = [
    [1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 1, 0, 1, 0, 1],
    [1, 0, 1, 0, 0, 0, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 1],
    [1, 0, 1, 0, 1, 0, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 1, 1, 1, 1, 1],
]
tile_width = 800 / len(world_map[0])
tile_height = 600 / len(world_map)
player_x = 1.5 * tile_width
player_y = 1.5 * tile_height
hitbox = pygame.Rect(0,0,30,33)
paused = False
state = "main"

# surfaces
cone_surface = pygame.Surface((800, 600), pygame.SRCALPHA)
shadow_surface = pygame.Surface((800, 600), pygame.SRCALPHA)

# colors
gray = (128,128,128)
red = (255,0,0)
black = (0,0,0)
white = (255,255,255)
dark_gray = (70, 70, 70)

# functions
def cast_ray(player_x, player_y, angle, game_map, tile_size, max_depth=800):
    sin_a = math.sin(angle)
    cos_a = math.cos(angle)

    for depth in range(0, max_depth, 1):
        target_x = player_x + depth * cos_a
        target_y = player_y + depth * sin_a
        map_col = int(target_x // tile_width)
        map_row = int(target_y // tile_height)
        
        # Check if coordinates fall outside the map boundaries
        if 0 <= map_row < len(game_map) and 0 <= map_col < len(game_map[0]):
            if game_map[map_row][map_col] > 0:
                return depth
        else:
            break # stop if out of map bounds
            
    return max_depth

def detect_wall(hitbox, player_x, player_y, dx, dy, game_map):
    hitbox.x = player_x - hitbox.width / 2
    hitbox.y = player_y - hitbox.height / 2

    # 1. Check X Axis Collision
    hitbox.x += dx
    for row_idx, row in enumerate(game_map):
        for col_idx, tile in enumerate(row):
            if tile == 1:
                wall = pygame.Rect(col_idx * tile_width, row_idx * tile_height, tile_width, tile_height)
                if hitbox.colliderect(wall):
                    if dx > 0:
                        hitbox.right = wall.left
                    if dx < 0:
                        hitbox.left = wall.right

    # 2. Check Y Axis Collision
    hitbox.y += dy
    for row_idx, row in enumerate(game_map):
        for col_idx, tile in enumerate(row):
            if tile == 1:
                wall = pygame.Rect(col_idx * tile_width, row_idx * tile_height, tile_width, tile_height)
                if hitbox.colliderect(wall):
                    if dy > 0:
                        hitbox.bottom = wall.top
                    if dy < 0:
                        hitbox.top = wall.bottom

    return hitbox.centerx, hitbox.centery
    
while running:
    for event in pygame.event.get():
	    if event.type == pygame.QUIT:
		    running = False
            
    keys = pygame.key.get_pressed()
    if keys[pygame.K_p] or keys[pygame.K_ESCAPE]:
        paused =  True
        state = "paused"
        
    # movement
    dx = 0
    dy = 0
    
    if keys[pygame.K_a] or keys[pygame.K_LEFT]:
        dx -= speed
    if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
        dx += speed
    if keys[pygame.K_w] or keys[pygame.K_UP]:
        dy -= speed
    if keys[pygame.K_s] or keys[pygame.K_DOWN]:
        dy += speed
    
    mouse_x, mouse_y = pygame.mouse.get_pos()
    angle = math.atan2(mouse_y - player_y, mouse_x - player_x)
    player_x, player_y = detect_wall(hitbox, player_x, player_y, dx, dy, world_map)
    screen.fill(black)
    
    # drawing
    for x in range(len(world_map)):
        for y in range(len(world_map[0])):
            tile_x = y*800 / len(world_map[0])
            tile_y = x*600 / len(world_map)
            if world_map[x][y] == 1:
                wall = pygame.draw.rect(screen,gray,(tile_x,tile_y,800 / len(world_map[0])-1,600 / len(world_map)-1))

            if world_map[x][y] == 0:
                floor = pygame.draw.rect(screen,white,(tile_x,tile_y,800 / len(world_map[0])-1,600 / len(world_map)-1))
    
    cone_points = [(player_x, player_y)]
    
    # raycasting
    start_angle = angle - (FOV / 2)
    for i in range(rays):
        ray_angle = start_angle + i * (FOV / rays)
        distance = cast_ray(player_x, player_y, ray_angle, world_map, tile_size)
    
        end_x = player_x + distance * math.cos(ray_angle)
        end_y = player_y + distance * math.sin(ray_angle)
        cone_points.append((end_x, end_y))
        
        #pygame.draw.line(screen, (0, 200, 100), (player_x, player_y), (end_x, end_y), 1 # draw the rays

    # drawing
    shadow_surface.fill((15, 15, 25, 220))
    shadow_surface.fill((0, 0, 0, 0)) 
    
    if len(cone_points) > 2:
        pygame.draw.polygon(shadow_surface, (0, 0, 0, 0), cone_points)
        pygame.draw.polygon(shadow_surface, (255, 255, 0, 60), cone_points)
        screen.blit(shadow_surface, (0, 0)) 

    screen.blit(shadow_surface, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
    
    for x in range(len(world_map)):
        for y in range(len(world_map[0])):
            tile_x = y * tile_width
            tile_y = x * tile_height
            if world_map[x][y] == 1:
                pygame.draw.rect(screen, dark_gray, (tile_x, tile_y, tile_width - 1, tile_height - 1))
    
    pygame.draw.circle(screen,red,(player_x,player_y),10)
    #hitbox.center = (player_x,player_y)
    #pygame.draw.rect(screen, red, hitbox,5)

    # window states
    if state == "main":
        paused = False
        
    if state == "paused":
        screen.fill((0,0,0))

    pygame.display.update()
    clock.tick(60)
pygame.quit()
