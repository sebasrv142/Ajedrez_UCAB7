import pygame
import globales as gb
import struct
import os

def verificar_credenciales(cedula_buscada, clave_buscada):
    """
    Analiza el archivo y distingue entre error de cédula o de clave.
    """
    if not os.path.exists(gb.ARCHIVO_USUARIOS): 
        return False, "cedula"
    
    cedula_existe = False
    cedula_buscada = cedula_buscada.strip()

    try:
        with open(gb.ARCHIVO_USUARIOS, "rb") as f:
            while True:
                bytes_reg = f.read(gb.CANTIDAD_BYTES_REGISTRO)
                if not bytes_reg: break
                
                datos = struct.unpack(gb.FORMATO_ESTRUCTURA_USUARIO, bytes_reg)
                u_ced = datos[0].decode('utf-8').strip('\x00').strip()
                
                if u_ced == cedula_buscada:
                    cedula_existe = True
                    u_nom = datos[1].decode('utf-8').strip('\x00').strip()
                    u_cla = datos[5].decode('utf-8').strip('\x00').strip()
                    
                    # Lógica de desencriptación (-2)
                    cla_des = "".join(chr(ord(c) - 2) for c in u_cla)

                    if cla_des == clave_buscada or u_cla == clave_buscada:
                        return True, u_nom
                    else:
                        return False, "clave"
    except: pass
    
    return (False, "cedula") if not cedula_existe else (False, "error")

def ejecutar(ventana):
    reloj = pygame.time.Clock()
    f_tit = pygame.font.SysFont("Arial", 32, bold=True)
    f_txt = pygame.font.SysFont("Arial", 20, bold=True)
    f_err = pygame.font.SysFont("Arial", 14, bold=True)
    
    id_jugador = 1
    logueados = []
    # [Etiqueta, Valor, EsClave, MensajeError]
    campos = [
        ["CÉDULA DE IDENTIDAD:", "", False, ""],
        ["CLAVE DE ACCESO:", "", True, ""]
    ]
    indice_activo = 0

    while id_jugador <= 2:
        ventana.fill((230, 230, 235))
        
        # Interfaz Base
        tit_s = f_tit.render(f"LOGIN: JUGADOR {id_jugador}", True, (30, 50, 100))
        ventana.blit(tit_s, (400 - tit_s.get_width()//2, 50))

        for i, c in enumerate(campos):
            y = 220 + (i * 120)
            ventana.blit(f_txt.render(c[0], True, (60, 60, 60)), (225, y - 35))
            
            # Color del borde (Azul si activo, Rojo si hay error)
            color_borde = (0, 120, 215) if i == indice_activo else (170, 170, 170)
            if c[3]: color_borde = (200, 0, 0)
            
            pygame.draw.rect(ventana, (255, 255, 255), (225, y, 350, 45), border_radius=8)
            pygame.draw.rect(ventana, color_borde, (225, y, 350, 45), 2, border_radius=8)
            
            # Ocultar clave a menos que se presione CTRL
            ver = pygame.key.get_pressed()[pygame.K_LCTRL] or pygame.key.get_pressed()[pygame.K_RCTRL]
            txt_mostrar = c[1] if (not c[2] or ver) else "*" * len(c[1])
            ventana.blit(f_txt.render(txt_mostrar, True, (0, 0, 0)), (235, y + 10))
            
            # Dibujar el error debajo del campo
            if c[3]:
                ventana.blit(f_err.render(c[3], True, (200, 0, 0)), (225, y + 50))

        pygame.display.flip()

        for ev in pygame.event.get():
            if ev.type == pygame.QUIT: return "SALIR"
            
            if ev.type == pygame.KEYDOWN:
                if ev.key == pygame.K_ESCAPE: return "MENU"
                
                # Movimiento con Flechas
                elif ev.key == pygame.K_UP: indice_activo = 0
                elif ev.key == pygame.K_DOWN: indice_activo = 1
                
                # Lógica de ENTER (Navegar + Validar)
                elif ev.key == pygame.K_RETURN:
                    if indice_activo == 0:
                        if not campos[0][1].strip():
                            campos[0][3] = "Por favor, ingrese su cédula."
                        else:
                            campos[0][3] = ""
                            indice_activo = 1 # Salta al siguiente campo
                    else:
                        # Si estamos en el campo clave (o presionamos enter de nuevo)
                        if not campos[0][1].strip():
                            indice_activo = 0
                            campos[0][3] = "Falta la cédula."
                        elif not campos[1][1].strip():
                            campos[1][3] = "Falta la clave."
                        else:
                            # Intentar validación real
                            exito, resultado = verificar_credenciales(campos[0][1], campos[1][1])
                            if exito:
                                if resultado in logueados:
                                    campos[0][3] = "El usuario ya está conectado."
                                    indice_activo = 0
                                else:
                                    logueados.append(resultado)
                                    id_jugador += 1
                                    # Reset para el siguiente jugador
                                    campos[0][1], campos[1][1], campos[0][3], campos[1][3] = "", "", "", ""
                                    indice_activo = 0
                            else:
                                if resultado == "cedula":
                                    campos[0][3] = "Esta cédula no existe en el sistema."
                                    indice_activo = 0 # Regresa el foco para corregir
                                elif resultado == "clave":
                                    campos[1][3] = "La clave es incorrecta."
                                    indice_activo = 1 # Mantiene el foco en clave

                elif ev.key == pygame.K_BACKSPACE:
                    campos[indice_activo][1] = campos[indice_activo][1][:-1]
                else:
                    if ev.unicode.isprintable() and len(campos[indice_activo][1]) < 20:
                        campos[indice_activo][1] += ev.unicode
                        # Limpiar error del campo actual mientras el usuario escribe
                        campos[indice_activo][3] = ""

        reloj.tick(30)

    gb.JUGADORES_ACTUALES = logueados
    return "JUEGO"