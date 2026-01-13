import globales as gb
import struct
from datetime import datetime

def actualizar_puntos_jugador(cedula_del_jugador, puntos_para_sumar):
    if not cedula_del_jugador or str(cedula_del_jugador) == "Invitado":
        return

    lista_de_registros = []
    usuario_encontrado = False
    ced_buscada_limpia = str(cedula_del_jugador).replace(".", "").replace("-", "").strip()
    
    try:
        if not os.path.exists(gb.ARCHIVO_USUARIOS): return

        with open(gb.ARCHIVO_USUARIOS, "rb") as archivo_lectura:
            while True:
                bloque = archivo_lectura.read(gb.CANTIDAD_BYTES_REGISTRO)
                if len(bloque) < gb.CANTIDAD_BYTES_REGISTRO: break
                
                datos_u = list(struct.unpack(gb.FORMATO_ESTRUCTURA_USUARIO, bloque))
                # datos_u[0] es cedula, datos_u[5] es el campo que usaremos (Clave/Puntos)
                ced_actual = datos_u[0].decode('utf-8').strip('\x00').strip()
                ced_actual_limpia = ced_actual.replace(".", "").replace("-", "")
                
                if ced_actual_limpia == ced_buscada_limpia:
                    # Intentamos leer lo que haya en el campo 5 como número
                    contenido_campo_5 = datos_u[5].decode('utf-8').strip('\x00').strip()
                    # Si no es número (es una clave), empezamos de 0 o mantenemos la lógica
                    puntos_actuales = int(contenido_campo_5) if contenido_campo_5.isdigit() else 0
                    
                    nuevo_total = puntos_actuales + puntos_para_sumar
                    # Re-empaquetamos (el '40s' del formato se encarga del tamaño)
                    datos_u[5] = str(nuevo_total).encode('utf-8')
                    usuario_encontrado = True
                
                lista_de_registros.append(struct.pack(gb.FORMATO_ESTRUCTURA_USUARIO, *datos_u))
        
        if usuario_encontrado:
            with open(gb.ARCHIVO_USUARIOS, "wb") as archivo_escritura:
                for registro in lista_de_registros:
                    archivo_escritura.write(registro)
    except Exception as e:
        print(f"Error crítico en datos: {e}")