import pygame
import globales as gb

IMAGENES_PIEZAS = {}
IMAGEN_CORONA = None 
ULTIMO_TAMANO_CELDA = 0

def obtener_medidas(dimension):
    """Calcula márgenes y tamaño de celda de forma centralizada."""
    margen_x, margen_y = 80, 80
    ancho_tablero = gb.ANCHO_VENTANA - 240 - margen_x
    tamano_celda = ancho_tablero // dimension
    return margen_x, margen_y, tamano_celda

def cargar_recursos_graficos(tamano_celda):
    global IMAGEN_CORONA
    piezas = {
        'P':'B_Peon','p':'N_Peon','T':'B_Torre','t':'N_Torre',
        'C':'B_Caballo','c':'N_Caballo','A':'B_Alfil','a':'N_Alfil',
        'D':'B_Dama', 'd':'N_Dama', 'R':'B_Rey', 'r':'N_Rey'
    }
    for letra, archivo in piezas.items():
        try:
            img = pygame.image.load(f"assets/{archivo}.png").convert_alpha()
            IMAGENES_PIEZAS[letra] = pygame.transform.scale(img, (tamano_celda, tamano_celda))
        except: IMAGENES_PIEZAS[letra] = None
    try:
        IMAGEN_CORONA = pygame.transform.scale(pygame.image.load("assets/corona.png"), (40, 40))
    except: pass

def dibujar_aviso_esc(ventana, x=650, y=565):
    """Dibuja el mensaje de salida en cualquier pantalla."""
    fuente_esc = pygame.font.SysFont("Verdana", 10, bold=True)
    # Fondo negro pequeño para que el verde resalte más
    pygame.draw.rect(ventana, (0, 0, 0), (x, y, 120, 20), border_radius=4)
    ventana.blit(fuente_esc.render("SALIDA: [ESC]", True, (0, 255, 0)), (x + 10, y + 2))

def dibujar_corona_ganador(ventana, x, y, ancho_texto):
    if IMAGEN_CORONA:
        ventana.blit(IMAGEN_CORONA, (x + (ancho_texto//2) - 20, y - 50))

def dibujar_historial(ventana, historial):
    """Bitácora lateral con mensaje de ESC en VERDE NEÓN."""
    x, y, w, h = 635, 270, 155, 320
    
    # 1. Fondo y bordes de la caja
    pygame.draw.rect(ventana, (10, 10, 15), (x, y, w, h), border_radius=8)
    pygame.draw.rect(ventana, (0, 200, 255), (x, y, w, h), 2, border_radius=8)
    
    # 2. Encabezado "BITÁCORA"
    f_tit = pygame.font.SysFont("Verdana", 13, bold=True)
    pygame.draw.rect(ventana, (0, 80, 150), (x+2, y+2, w-4, 25), border_top_left_radius=8, border_top_right_radius=8)
    ventana.blit(f_tit.render("BITÁCORA", True, (255, 255, 255)), (x + 35, y + 6))

    # --- 3. MENSAJE DE SALIDA EN VERDE NEÓN (POSICIÓN FIJA SUPERIOR) ---
    f_salida = pygame.font.SysFont("Verdana", 11, bold=True)
    # Lo ponemos justo debajo de la franja azul del título
    ventana.blit(f_salida.render("> ESC: SALIR", True, (0, 255, 0)), (x + 30, y + 35))

    # 4. Movimientos (comienzan más abajo: y + 60)
    f_hist = pygame.font.SysFont("Consolas", 11, bold=True)
    # Mostramos máximo 11 movimientos para que no tapen el mensaje verde
    for i, linea in enumerate(historial[-11:]): 
        color = (0, 255, 150) if ">" in linea else (255, 255, 0) if "Sorteo" in linea else (255, 50, 50) if "!" in linea else (220, 220, 220)
        ventana.blit(f_hist.render(linea, True, color), (x + 10, y + 60 + (i * 20)))

def dibujar_paneles_jugadores(ventana, j1, j2, turno_blancas):
    f_nom = pygame.font.SysFont("Verdana", 14, bold=True)
    f_pts = pygame.font.SysFont("Consolas", 32, bold=True)
    for i, datos in enumerate([j1, j2]):
        y_pos = 30 if i == 0 else 140
        activo = (i == 0 and turno_blancas) or (i == 1 and not turno_blancas)
        color_txt = (255, 255, 255) if activo else (100, 100, 100)
        pygame.draw.rect(ventana, (30, 30, 40), (635, y_pos, 155, 80), border_radius=10)
        ventana.blit(f_nom.render(str(datos[0]).upper()[:12], True, color_txt), (645, y_pos + 10))
        ventana.blit(f_pts.render(str(datos[2]).zfill(2), True, (0, 255, 255)), (685, y_pos + 35))

def imprimir_tablero_dinamico(ventana, matriz, dimension, sugerencias, es_turno_blancas):
    global ULTIMO_TAMANO_CELDA
    m_x, m_y, tam = obtener_medidas(dimension)
    if tam != ULTIMO_TAMANO_CELDA:
        cargar_recursos_graficos(tam)
        ULTIMO_TAMANO_CELDA = tam

    fuente = pygame.font.SysFont("Verdana", 12 if dimension <= 14 else 9, bold=True)
    letras = [chr(65+i) if i<26 else f"A{chr(65+i-26)}" for i in range(dimension)]

    for f in range(dimension):
        ventana.blit(fuente.render(str(dimension-f), True, (255,255,255)), (m_x-30, m_y + f*tam + tam//3))
        for c in range(dimension):
            rect = (m_x + c*tam, m_y + f*tam, tam, tam)
            color = (240, 217, 181) if (f+c)%2==0 else (181, 136, 99)
            pygame.draw.rect(ventana, color, rect)
            pygame.draw.rect(ventana, (20,20,20), rect, 1)
            
            pieza = matriz[f][c]
            if pieza in IMAGENES_PIEZAS:
                ventana.blit(IMAGENES_PIEZAS[pieza], (rect[0], rect[1]))
            
            if (f, c) in sugerencias:
                color_s = (255,0,0,160) if matriz[f][c] != gb.VACIO else (0,255,0,160)
                s = pygame.Surface((tam, tam), pygame.SRCALPHA)
                pygame.draw.circle(s, color_s, (tam//2, tam//2), tam//4, 3)
                ventana.blit(s, (rect[0], rect[1]))

            if f == dimension - 1:
                txt_l = fuente.render(letras[c], True, (255,255,255))
                ventana.blit(txt_l, (rect[0] + tam//2 - 5, rect[1] + tam + 5))

def convertir_posicion_a_coordenada(pos, dimension):
    m_x, m_y, tam = obtener_medidas(dimension)
    x, y = pos
    col, fil = (x - m_x) // tam, (y - m_y) // tam
    if 0 <= col < dimension and 0 <= fil < dimension: return int(fil), int(col)
    return None