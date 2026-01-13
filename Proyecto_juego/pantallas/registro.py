import pygame
import globales as gb
import struct
from . import logica_registro as logica

def dibujar_campo_entrada(ventana, posicion_x, posicion_y, ancho_recuadro, etiqueta_texto, valor_actual, esta_activo, mensaje_error, mostrar_texto_real, posicion_cursor, es_clave=False):
    f_etiqueta = pygame.font.SysFont("Arial", 18, bold=True)
    f_error = pygame.font.SysFont("Arial", 14, bold=True)
    f_info = pygame.font.SysFont("Arial", 12, italic=True)
    
    color_b = (0, 120, 215) if esta_activo else (200, 0, 0) if mensaje_error else (50, 50, 50)
    
    ventana.blit(f_etiqueta.render(etiqueta_texto, True, (30, 30, 30)), (posicion_x, posicion_y - 25))
    pygame.draw.rect(ventana, (255, 255, 255), (posicion_x, posicion_y, ancho_recuadro, 35))
    pygame.draw.rect(ventana, color_b, (posicion_x, posicion_y, ancho_recuadro, 35), 2 if esta_activo else 1)
    
    texto_v = valor_actual if mostrar_texto_real else "*" * len(valor_actual)
    superficie_t = pygame.font.SysFont("Arial", 20).render(texto_v, True, (0, 0, 0))
    ventana.blit(superficie_t, (posicion_x + 10, posicion_y + 5))
    
    if esta_activo and (pygame.time.get_ticks() // 500) % 2 == 0:
        ancho_p = pygame.font.SysFont("Arial", 20).render(texto_v[:posicion_cursor], True, (0, 0, 0)).get_width()
        pygame.draw.line(ventana, (0, 0, 0), (posicion_x + 10 + ancho_p, posicion_y + 5), (posicion_x + 10 + ancho_p, posicion_y + 30), 2)
    
    if mensaje_error:
        ventana.blit(f_error.render(f"<-- {mensaje_error}", True, (220, 0, 0)), (posicion_x + ancho_recuadro + 15, posicion_y + 8))
    
    if es_clave:
        ventana.blit(f_info.render("Mantén presionado [CTRL] para ver", True, (80, 80, 80)), (posicion_x, posicion_y + 38))

def preguntar_encriptacion(ventana):
    f_msg = pygame.font.SysFont("Arial", 20, bold=True)
    overlay = pygame.Surface((800, 600), pygame.SRCALPHA)
    overlay.fill((0, 0, 0, 180))
    ventana.blit(overlay, (0,0))
    pygame.draw.rect(ventana, (255, 255, 255), (200, 250, 400, 120), border_radius=10)
    pygame.draw.rect(ventana, (0, 120, 215), (200, 250, 400, 120), 3, border_radius=10)
    ventana.blit(f_msg.render("¿Quieres cifrar tu clave?", True, (0, 0, 0)), (285, 275))
    ventana.blit(f_msg.render("[S] SÍ  |  [N] NO", True, (50, 50, 50)), (335, 315))
    pygame.display.flip()
    
    seleccion = None
    while seleccion is None:
        for ev in pygame.event.get():
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_s: seleccion = True
                elif ev.key == pygame.K_n: seleccion = False
    return seleccion

def ejecutar(ventana):
    reloj = pygame.time.Clock()
    f_titulo = pygame.font.SysFont("Arial", 32, bold=True)
    f_ayuda = pygame.font.SysFont("Consolas", 14, bold=True)
    
    # [Etiqueta, Valor, Cursor, MostrarTexto, Error]
    lista_campos = [
        ["Cédula:", "", 0, True, ""],
        ["Nombre Completo:", "", 0, True, ""],
        ["Sexo:", "", 0, True, ""],
        ["Fecha Nacimiento:", "", 0, True, ""],
        ["Correo:", "", 0, True, ""],
        ["Clave:", "", 0, False, ""]
    ]
    
    indice_activo = 0
    corriendo = True

    while corriendo:
        ventana.fill((230, 230, 235))
        ventana.blit(f_titulo.render("REGISTRO DE NUEVO JUGADOR", True, (20, 40, 80)), (50, 20))
        
        pygame.draw.rect(ventana, (40, 40, 50), (0, 550, 800, 50))
        ayuda_txt = "[FLECHAS]: Navegar | [ENTER]: Siguiente/Registrar | [ESC]: Volver"
        ventana.blit(f_ayuda.render(ayuda_txt, True, (255, 255, 255)), (20, 565))

        teclas = pygame.key.get_pressed()
        lista_campos[5][3] = True if (teclas[pygame.K_LCTRL] or teclas[pygame.K_RCTRL]) else False

        for i, campo in enumerate(lista_campos):
            dibujar_campo_entrada(ventana, 50, 95 + (i * 70), 380, campo[0], campo[1], i == indice_activo, campo[4], campo[3], campo[2], es_clave=(i == 5))

        pygame.display.flip()

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT: return "SALIR"
            
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE: return "MENU"
                elif ev.key == pygame.K_UP: indice_activo = (indice_activo - 1) % len(lista_campos)
                elif ev.key == pygame.K_DOWN: indice_activo = (indice_activo + 1) % len(lista_campos)
                elif ev.key == pygame.K_LEFT and lista_campos[indice_activo][2] > 0:
                    lista_campos[indice_activo][2] -= 1
                elif ev.key == pygame.K_RIGHT and lista_campos[indice_activo][2] < len(lista_campos[indice_activo][1]):
                    lista_campos[indice_activo][2] += 1
                
                elif ev.key == pygame.K_RETURN:
                    val_actual = lista_campos[indice_activo][1].strip()
                    res, msg = logica.validar_campo_especifico(indice_activo, val_actual)
                    
                    if not val_actual:
                        lista_campos[indice_activo][4] = "Este campo es obligatorio"
                    elif not res:
                        lista_campos[indice_activo][4] = msg
                    else:
                        lista_campos[indice_activo][4] = "" 
                        if indice_activo < len(lista_campos) - 1:
                            indice_activo += 1 
                        else:
                            # ESCANEO FINAL SIN BREAK
                            primer_error = -1
                            i_scan = 0
                            while i_scan < len(lista_campos):
                                v_scan = lista_campos[i_scan][1].strip()
                                r_scan, m_scan = logica.validar_campo_especifico(i_scan, v_scan)
                                
                                if not v_scan:
                                    lista_campos[i_scan][4] = "Este campo es obligatorio"
                                    if primer_error == -1: primer_error = i_scan
                                elif not r_scan:
                                    lista_campos[i_scan][4] = m_scan
                                    if primer_error == -1: primer_error = i_scan
                                i_scan += 1
                            
                            if primer_error != -1:
                                indice_activo = primer_error
                            else:
                                # TODO OK: GUARDAR
                                clave_final = lista_campos[5][1]
                                if preguntar_encriptacion(ventana):
                                    clave_final = logica.encriptar_clave(clave_final)
                                reg = struct.pack(gb.FORMATO_ESTRUCTURA_USUARIO, 
                                    lista_campos[0][1].encode('utf-8'), lista_campos[1][1].encode('utf-8'), 
                                    lista_campos[2][1].encode('utf-8'), lista_campos[3][1].encode('utf-8'), 
                                    lista_campos[4][1].encode('utf-8'), clave_final.encode('utf-8'))
                                with open(gb.ARCHIVO_USUARIOS, "ab") as f: f.write(reg)
                                return "MENU"

                else:
                    txt, cur = lista_campos[indice_activo][1], lista_campos[indice_activo][2]
                    if ev.key == pygame.K_BACKSPACE and cur > 0:
                        lista_campos[indice_activo][1] = txt[:cur-1] + txt[cur:]
                        lista_campos[indice_activo][2] -= 1
                    elif ev.unicode.isprintable() and len(txt) < 30 and ev.key not in [pygame.K_LCTRL, pygame.K_RCTRL]:
                        if indice_activo == 0:
                            if ev.unicode.isdigit() or ev.unicode == ".":
                                lista_campos[0][1] = txt[:cur] + ev.unicode + txt[cur:]
                                lista_campos[0][2] += 1
                                lista_campos[0][4] = ""
                            else:
                                lista_campos[0][4] = "Solo números y puntos"
                        else:
                            lista_campos[indice_activo][1] = txt[:cur] + ev.unicode + txt[cur:]
                            lista_campos[indice_activo][2] += 1
                            lista_campos[indice_activo][4] = ""
        reloj.tick(30)