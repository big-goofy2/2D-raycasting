import pygame
import math

pygame.display.set_caption("2D raycasting")
screen = pygame.display.set_mode((800,600))

# constants
running = True
rays = 800/4
FOV = 60*(math.pi/180)
tile_size = 32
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

# colors
gray = (128,128,128)

while running:
    for event in pygame.event.get():
	    if event.type == pygame.QUIT:
		    running = False
            
    screen.fill((0,0,0))
    for x in range(len(world_map)):
        for y in range(len(world_map[0])):
            tile_x = y*800 / len(world_map[0])
            tile_y = x*600 / len(world_map)
            if world_map[x][y] == 1:
                pygame.draw.rect(screen,gray,(tile_x,tile_y,800 / len(world_map[0])-1,600 / len(world_map)-1))
            if world_map[x][y] == 0:
                pygame.draw.rect(screen,(255,255,255),(tile_x,tile_y,800 / len(world_map[0])-1,600 / len(world_map)-1))

    
    pygame.display.update()
pygame.quit()
