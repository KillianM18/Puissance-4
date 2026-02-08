# Puissance 4

import pygame
import sys

# Constantes
nb_lines = 6
nb_columns = 7
size_box = 100
beam = size_box // 2 - 5

width = nb_columns * size_box
height = (nb_lines + 1) * size_box

# Couleurs
blue = (0, 0, 255)
black = (0, 0, 0)
red = (255, 0, 0)
yellow = (255, 255, 0)
white = (255, 255, 255)
grey = (180, 180, 180)

pygame.init()

font = pygame.font.SysFont("arial", 50)
small_font = pygame.font.SysFont("arial", 35)
window = pygame.display.set_mode((width, height))
pygame.display.set_caption("Puissance 4")

# Fonctions
def create_grid():
    return [[0 for j in range(nb_columns)] for i in range(nb_lines)]

def draw_grid(g):
    for column in range(nb_columns):
        for line in range(nb_lines):
            pygame.draw.rect(window, blue, (column * size_box, (line + 1) * size_box, size_box, size_box))
            color = black
            if g[line][column] == 1:
                color = red
            elif g [line][column] == 2:
                color = yellow
            pygame.draw.circle(window, color, (column * size_box + size_box // 2, (line + 1) * size_box + size_box // 2), size_box // 2 - 5)
    pygame.display.update()

def lowest_available_box(g, col):
    for line in range(nb_lines - 1, -1, -1):
        if g[line][col] == 0:
            return line
    return None

# Vérification récursive des alignements
def count_alignment(g, line, column, dir_line, dir_column, player, cpt=0):
    if not (0 <= line < nb_lines and 0 <= column < nb_columns):
        return cpt
    if g[line][column] != player:
        return cpt
    return count_alignment(g, line + dir_line, column + dir_column, dir_line, dir_column, player, cpt + 1)

def victory(g, line, column, player):
    directions = [(1, 0), (0, 1), (1, 1), (1, -1)]
    for dir_line, dir_column in directions:
        total = (count_alignment(g, line, column, dir_line, dir_column, player) + count_alignment(g, line, column, -dir_line, -dir_column, player)-1)
        if total >= 4:
            return True
    return False
    

def display_message(txt, color):
    label = font.render(txt, True, color)
    window.blit(label, (40, 10))
    pygame.display.update()
    pygame.time.wait(2500)

# Menu Principal
def draw_button(txt, x, y, width, height, color, hover_color, mouse_pos):
    if x < mouse_pos[0] < x + width and y < mouse_pos[1] < y + height:
        pygame.draw.rect(window, hover_color, (x, y, width, height), border_radius=15)
        is_hover = True
    else:
        pygame.draw.rect(window, color, (x, y, width, height), border_radius=15)
        is_hover = False

    text_render = small_font.render(txt, True, white)
    text_rect = text_render.get_rect(center=(x + width // 2, y + height // 2))
    window.blit(text_render, text_rect)
    return is_hover

def main_menu():
    while True:
        window.fill((30, 30, 60))
        title = font.render("Puissance 4", True, yellow)
        window.blit(title, (width // 2 - title.get_width() // 2, 120))

        mouse_pos = pygame.mouse.get_pos()

        play_hover = draw_button("Play", width // 2 - 100, 300, 200, 70, blue, (0, 120, 255), mouse_pos)
        quit_hover = draw_button("Exit", width // 2 - 100, 400, 200, 70, red, (255, 50, 50), mouse_pos)
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if play_hover:
                    play()
                elif quit_hover:
                    pygame.quit()
                    sys.exit()

        pygame.display.update()

# Jeu 
def play():
    grid = create_grid()
    tour = 1
    end = False

    draw_grid(grid)

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if not end and event.type == pygame.MOUSEMOTION:
                pygame.draw.rect(window, black, (0, 0, width, size_box))
                posx = event.pos[0]
                color = red if tour == 1 else yellow
                pygame.draw.circle(window, color, (posx, size_box // 2), beam)
                pygame.display.update()

            if not end and event.type == pygame.MOUSEBUTTONDOWN:
                posx = event.pos[0]
                column = posx // size_box
                line = lowest_available_box(grid, column)
                
                if line is not None:
                    grid[line][column] = tour
                    draw_grid(grid)

                    # Vérification de victoire après la pose
                    if victory(grid, line, column, tour):
                        color = red if tour == 1 else yellow
                        display_message(f"Player {tour} win !", color)
                        return 
                    
                    # Vérification match nul
                    elif all(grid[0][c] != 0 for c in range(nb_columns)):
                        display_message("Match Nul !", grey)
                        return

                    # Changement de tour
                    if not end:
                        tour = 2 if tour == 1 else 1

            # Gestion de sortie du jeu
            if end and event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN or event.key == pygame.K_ESCAPE:
                    return 

        pygame.display.update()

if __name__ == "__main__":
    main_menu()
