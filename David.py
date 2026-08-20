import pygame
import random
import sys
ancho=600
alto=500
pygame.init()
pantalla=pygame.display.set_mode((ancho,alto))
pygame.display.set_caption("Space Invaders")
reloj=pygame.time.Clock()
jugador_x=270
jugador_y=450
tamaño=50
enemigo_x=random.randint(0,550)
enemigo_y=-50
impulso=-20
gravedad=1
velocidad_enemigo=5
velocidad=0.1
velocidad_y=5
fuente=pygame.font.SysFont("Arial",30)
en_el_suelo=True
puntos=0
balas=[]
while True:
    for evento in pygame.event.get():
        if evento.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    tecla=pygame.key.get_pressed()
    if tecla[pygame.K_z]:
        nueva_bala=pygame.Rect(jugador_x-tamaño//2-5,jugador_y,10,20)
        if len(balas)<5:
            balas.append(nueva_bala)
    if tecla[pygame.K_LEFT] and jugador_x>0:
        jugador_x-=7
    if tecla[pygame.K_RIGHT] and jugador_x<ancho-tamaño:
        jugador_x+=7
    if tecla[pygame.K_SPACE] and en_el_suelo:
        velocidad=impulso
        en_el_suelo=False
    velocidad+=gravedad
    jugador_y+=velocidad
    if jugador_y>=450:
        jugador_y=450
        en_el_suelo=True
    
    enemigo_y+=velocidad_enemigo
    if enemigo_y>alto:
        enemigo_x=random.randint(0,550)
        enemigo_y=-50
        velocidad_enemigo+=1
        puntos+=1
    rect_jugador=pygame.Rect(jugador_x,jugador_y,tamaño,tamaño) 
    rect_enemigo=pygame.Rect(enemigo_x,enemigo_y,tamaño,tamaño)
    for bala in balas[:]:
        bala.y-=10
        if bala.colliderect(rect_enemigo):
            enemigo_x=random.randint(0,550)
            enemigo_y=-50
            balas.remove(bala)
            puntos+=2
        elif bala.y<0:
            balas.remove(bala)
    if rect_jugador.colliderect(rect_enemigo):
        print("GAME OVER")
        print("Puntos:",puntos)
        pygame.quit() 
        sys.exit()       
    pantalla.fill((0,0,0))
    texto_marcador=fuente.render(f"Puntos:{puntos}",True,(255,255,255))
    pantalla.blit(texto_marcador,(10,10))
    for bala in balas:
        pygame.draw.rect(pantalla,(0,255,0),bala)
    pygame.draw.rect(pantalla,(0,255,0),rect_jugador)
    pygame.draw.rect(pantalla,(255,0,0),rect_enemigo)
    pygame.display.flip()
    reloj.tick(60)                                          
