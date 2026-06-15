# importa a biblioteca pygame
import pygame

# importa a função randint para gerar números aleatórios
from random import randint

# inicializa todos os módulos do pygame
pygame.init()

# cria a janela do jogo com largura 1280 e altura 720
screen = pygame.display.set_mode((1280, 720))

# definição das cores em formato rgb
VERDE = (0, 255, 0)   # verde
BRANCO = (255, 255, 255)  # branco
AZUL = (0, 0, 255)        # azul

# controla o loop principal do jogo
running = True

# posição inicial do retângulo controlado pelo mouse
x = 640
y = 360

# tamanho usado para limitar o movimento horizontal
raio = 50

# pontuação do jogador
placar = 0

# posição inicial do alvo azul
r2_x = 300
r2_y = 300

# função responsável por desenhar o placar na tela
def desenha_placar():

    # cria uma fonte padrão com tamanho 40
    fonte = pygame.font.Font(None, 40)

    # gera a imagem do texto do placar
    texto = fonte.render(f'Placar: {placar}', True, BRANCO)

    # desenha o texto na posição (5, 5)
    screen.blit(texto, (5, 5))

# loop principal do jogo
while running:

    # percorre todos os eventos do pygame
    for event in pygame.event.get():

        # verifica se o usuário clicou para fechar a janela
        if event.type == pygame.QUIT:
            running = False

    # obtém a posição atual do mouse
    posi = pygame.mouse.get_pos()

    # impede que o retângulo verde saia da tela horizontalmente
    if posi[0] + raio < 1280 and posi[0] - raio > 0:
        x = posi[0]

    # atualiza a posição vertical
    y = posi[1]

    # pinta toda a tela de preto
    screen.fill("black")

    # desenha o retângulo verde que segue o mouse
    Rect1 = pygame.draw.rect(screen, VERDE, (x, y, 50, 50))

    # desenha o retângulo azul (alvo)
    Rect2 = pygame.draw.rect(screen, AZUL, (r2_x, r2_y, 50, 50))

    # verifica se os dois retângulos colidiram
    if Rect1.colliderect(Rect2):

        # soma um ponto ao placar
        placar += 1

        # move o alvo azul para uma posição aleatória
        r2_x = randint(0, 1200)
        r2_y = randint(0, 700)

        # encerra o jogo quando atingir 10 pontos
        if placar > 9:
            running = False

    # desenha o placar
    desenha_placar()

    # atualiza a tela
    pygame.display.flip()

# encerra o pygame
pygame.quit()