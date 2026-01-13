import struct
import os
import pygame

# --- CONFIGURACIÓN DE RUTAS ---
NOMBRE_CARPETA = "archivos_sistema"
if not os.path.exists(NOMBRE_CARPETA):
    os.makedirs(NOMBRE_CARPETA)

# --- CONFIGURACIÓN BINARIA (VERSION ACTUAL) ---

# Estructura: Cedula(10), Nombre(30), Sexo(1), Fecha(10), Correo(15), Clave(40)
# NOTA: Esta es la estructura que definiste en tu version vieja. 
# Si la vas a mantener igual, no cambies esta cadena.
FORMATO_ESTRUCTURA_USUARIO = "10s30s1s10s15s40s"
CANTIDAD_BYTES_REGISTRO = struct.calcsize(FORMATO_ESTRUCTURA_USUARIO) # 106 bytes
ARCHIVO_USUARIOS = os.path.join(NOMBRE_CARPETA, "JUGADORES.bin")

# --- COMPATIBILIDAD CON VERSIONES ---
# Si en algún momento cambias el formato arriba, guarda aquí el viejo para el Login
FORMATO_VIEJO_106 = "10s30s1s10s15s40s"
TAMANIO_VIEJO_106 = 106

# --- JUEGO Y MOVIMIENTOS ---
ARCHIVO_JUEGOS = os.path.join(NOMBRE_CARPETA, "JUEGO.bin")
FORMATO_REGISTRO_JUEGO = "i10s15s2s5s15s2s5s"
CANTIDAD_BYTES_JUEGO = struct.calcsize(FORMATO_REGISTRO_JUEGO)

ARCHIVO_MOVIMIENTOS = os.path.join(NOMBRE_CARPETA, "MOVIMIENTOS.bin")
FORMATO_MOVIMIENTO = "i2s10s8s10si" 
CANTIDAD_BYTES_MOVIMIENTO = struct.calcsize(FORMATO_MOVIMIENTO)

# --- VARIABLES DE SESIÓN ---
# Aquí guardaremos los NOMBRES de los jugadores que se logueen con éxito
JUGADORES_ACTUALES = [] 
ID_SESION_JUGADOR_UNO = ""
ID_SESION_JUGADOR_DOS = ""

# --- CONFIGURACIÓN VISUAL ---
ANCHO_VENTANA = 800
ALTO_VENTANA = 600
COLOR_FONDO = (255, 255, 255)
COLOR_TABLERO_CLARO = (238, 238, 210)
COLOR_TABLERO_OSCURO = (118, 150, 86)

# --- LÓGICA DE TABLERO ---
DIMENSION_TABLERO = 8
VACIO = "·"

def cargar_imagen(nombre_archivo, escala=None):
    ruta = os.path.join("assets", nombre_archivo)
    try:
        imagen = pygame.image.load(ruta).convert_alpha()
        if escala:
            imagen = pygame.transform.scale(imagen, escala)
        return imagen
    except:
        return None