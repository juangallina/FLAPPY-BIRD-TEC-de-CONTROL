# menu de pajaro flojo

import pygame, sys, math

pygame.init()
ANCHO, ALTO = 480, 720
VENTANA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Pajaro Flojo - Menú")
FPS = 60

# Fuentes
FUENTE = pygame.font.SysFont("Showcard Gothic", 20)
FUENTE_GRANDE = pygame.font.SysFont("Showcard Gothic", 38, bold=True)

# Colores
BLANCO = (255,255,255)
NEGRO = (0,0,0)
CELESTE = (95,165,255)
VERDE = (60,180,75)
ROJO = (214,70,70)
AMARILLO = (245,200,60)
AZUL = (80,140,210)
GRIS = (160,160,160)

# --------------------
# Clase Button
# --------------------
class Button:
    def __init__(self, text, x, y, w, h, col, col_hover, action=None):
        self.text = text
        self.rect = pygame.Rect(x,y,w,h)
        self.col = col
        self.col_hover = col_hover
        self.action = action
    def draw(self, surf):
        mouse = pygame.mouse.get_pos()
        hover = self.rect.collidepoint(mouse)
        color = self.col_hover if hover else self.col
        pygame.draw.rect(surf, color, self.rect, border_radius=10)
        txt = FUENTE.render(self.text, True, NEGRO)
        surf.blit(txt, txt.get_rect(center=self.rect.center))
    def click(self, pos):
        if self.rect.collidepoint(pos) and self.action:
            self.action()

# --------------------
# Estados y funciones
# --------------------
state = "menu"
clock = pygame.time.Clock()

def set_state(s):
    global state
    state = s

def main_menu_buttons():
    return [
        Button("Jugar", ANCHO//2-110, 220, 220, 48, VERDE, AMARILLO, lambda: set_state("play")),
        Button("Skins", ANCHO//2-110, 290, 220, 48, AZUL, AMARILLO, lambda: set_state("skins")),
        Button("Récords", ANCHO//2-110, 360, 220, 48, GRIS, AMARILLO, lambda: set_state("records")),
        Button("Opciones", ANCHO//2-110, 430, 220, 48, GRIS, AMARILLO, lambda: set_state("options")),
        Button("Salir", ANCHO//2-110, 500, 220, 48, ROJO, AMARILLO, lambda: pygame.quit() or sys.exit())
    ]

# --------------------
# Main loop
# --------------------
def main():
    global state
    botones = main_menu_buttons()

    while True:
        clock.tick(FPS)
        VENTANA.fill(CELESTE)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos
                for b in botones:
                    b.click(pos)
            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if state != "menu":
                    set_state("menu")

        if state == "menu":
            # título animado
            t = (pygame.time.get_ticks() * 0.002) % (2*math.pi)
            title_y = 110 + math.sin(t)*8
            txt = FUENTE_GRANDE.render("PÁJARO FLOJO", True, BLANCO)
            VENTANA.blit(txt, (ANCHO//2 - txt.get_width()//2, int(title_y)))
            subtitle = FUENTE.render("Espacio/Click para aletear  •  ESC: menú", True, BLANCO)
            VENTANA.blit(subtitle, (ANCHO//2 - subtitle.get_width()//2, 170))
            botones = main_menu_buttons()
            for b in botones:
                b.draw(VENTANA)
        else:
            # pantallas de prueba (aún sin implementar)
            txt = FUENTE_GRANDE.render(f"{state}", True, BLANCO)
            VENTANA.blit(txt, (ANCHO//2 - txt.get_width()//2, ALTO//2))

        pygame.display.flip()

if __name__ == "__main__":
    main()
