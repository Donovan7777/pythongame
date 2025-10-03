## Importation des librairies necessaires
import pygame
import random
import time

## Initialisation de pygame
pygame.init()

## Configuration de l'affichage et autres parametres du jeu
largeur_ecran = 600
hauteur_ecran = 800
cube_col = (0, 200, 0)
fond_jeu = (0, 0, 0)
finjeu = (255, 255, 0)
cube_enemy = (255, 0, 0)
display = pygame.display.set_mode((largeur_ecran, hauteur_ecran))
pygame.display.set_caption("Dodge Cube avec pygame")
f_rate = pygame.time.Clock()
detail_joueur = 45
vitesse_joueur = 15
detail_jeu = 45
font = pygame.font.SysFont("calibri", 25)

## Fichier highscore
HIGHSCORE_FILE = "highscore.txt"

def load_highscore():
    try:
        with open(HIGHSCORE_FILE, "r") as f:
            return int(f.read().strip())
    except:
        return 0

def save_highscore(score):
    with open(HIGHSCORE_FILE, "w") as f:
        f.write(str(score))

## Fonctions gerant la collision
def collision(mvm_joueur, enemy_pos, detail_jeu, detail_joueur):
    JoueurX, JoueurY = mvm_joueur
    EnemyX, EnemyY = enemy_pos
    if (EnemyX < JoueurX < EnemyX + detail_jeu or EnemyX < JoueurX + detail_joueur < EnemyX + detail_jeu) and \
            (EnemyY < JoueurY < EnemyY + detail_jeu or EnemyY < JoueurY + detail_joueur < EnemyY + detail_jeu):
        return True
    return False

## Detection touche gauche
def touche_gauche(cle, mvm_joueur, vitesse_joueur):
    if cle[pygame.K_LEFT]:
        mvm_joueur[0] -= vitesse_joueur

## Detection touche droite
def touche_droite(cle, mvm_joueur, vitesse_joueur):
    if cle[pygame.K_RIGHT]:
        mvm_joueur[0] += vitesse_joueur

## Fenetre de jeu
def fenetre(Mygame, mvm_joueur, position_1, position_2, detail_jeu, detail_joueur, points, highscore):
    display.fill(fond_jeu)
    Mygame.draw.rect(display, cube_enemy, (position_1[0], position_1[1], detail_jeu, detail_jeu))
    Mygame.draw.rect(display, cube_enemy, (position_2[0], position_2[1], detail_jeu, detail_jeu))
    Mygame.draw.rect(display, cube_col, (mvm_joueur[0], mvm_joueur[1], detail_joueur, detail_joueur))
    score_txt = font.render("Score: {}".format(points), True, cube_col)
    highscore_txt = font.render("High Score: {}".format(highscore), True, (255, 255, 255))
    display.blit(score_txt, (10, 10))
    display.blit(highscore_txt, (10, 40))
    Mygame.display.update()
    f_rate.tick(30)

## Fonction principale d une partie
def run_game(highscore):
    mvm_joueur = [largeur_ecran // 2, hauteur_ecran - 2 * detail_joueur]
    position_1 = [random.randint(0, largeur_ecran - detail_jeu), 0]
    position_2 = [random.randint(0, largeur_ecran - detail_jeu), 0]
    vitesse_jeu_d = 10
    points = 0
    game_over = False

    while not game_over:
        keys = pygame.key.get_pressed()
        ## Faire quitter le jeu
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return None, highscore  # quitte completement

        touche_gauche(keys, mvm_joueur, vitesse_joueur)
        touche_droite(keys, mvm_joueur, vitesse_joueur)

        if mvm_joueur[0] < 0:
            mvm_joueur[0] = 0
        elif mvm_joueur[0] > largeur_ecran - detail_joueur:
            mvm_joueur[0] = largeur_ecran - detail_joueur

        # Mouvements des ennemis
        position_1[1] += vitesse_jeu_d
        position_2[1] += vitesse_jeu_d

        if position_1[1] > hauteur_ecran:
            position_1 = [random.randint(0, largeur_ecran - detail_jeu), 0]
            points += 1
            vitesse_jeu_d += 0.25

        if position_2[1] > hauteur_ecran:
            position_2 = [random.randint(0, largeur_ecran - detail_jeu), 0]
            points += 1
            vitesse_jeu_d += 0.25

        if collision(mvm_joueur, position_1, detail_jeu, detail_joueur) or \
           collision(mvm_joueur, position_2, detail_jeu, detail_joueur):
            game_over = True

        fenetre(pygame, mvm_joueur, position_1, position_2, detail_jeu, detail_joueur, points, highscore)

    # mise a jour du highscore
    if points > highscore:
        highscore = points
        save_highscore(highscore)

    return points, highscore

## Boucle principale du programme
if __name__ == "__main__":
    running = True
    highscore = load_highscore()

    while running:
        score, highscore = run_game(highscore)
        if score is None:  # joueur a ferme la fenetre
            break

        # Affichage ecran fin
        display.fill(fond_jeu)
        game_over_txt = font.render("Score final : {}".format(score), True, cube_col)
        continuer = font.render("Appuyez sur 'q' pour quitter, autre touche pour rejouer", True, finjeu)
        display.blit(game_over_txt, (largeur_ecran // 2 - 200, hauteur_ecran // 2 - 60))
        display.blit(continuer, (largeur_ecran // 2 - 200, hauteur_ecran // 2 - 20))
        pygame.display.update()

        # Attendre decision joueur
        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                    waiting = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q:
                        running = False
                    waiting = False

    pygame.quit()
