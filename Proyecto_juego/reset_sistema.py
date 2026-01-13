import os
import shutil

def limpiar_sistema():
    carpeta = "archivos_sistema"
    
    print("=== ASISTENTE DE LIMPIEZA DE DATOS ===")
    confirmacion = input(f"¿Estás seguro de borrar TODOS los datos en '{carpeta}'? (s/n): ")
    
    if confirmacion.lower() == 's':
        if os.path.exists(carpeta):
            try:
                # Borramos todo el contenido de la carpeta
                for archivo in os.listdir(carpeta):
                    ruta_archivo = os.path.join(carpeta, archivo)
                    if os.path.isfile(ruta_archivo):
                        os.remove(ruta_archivo)
                        print(f"Archivo eliminado: {archivo}")
                
                print("\n[ÉXITO] La carpeta está limpia. Ya puedes registrar usuarios nuevos.")
            except Exception as e:
                print(f"Error al limpiar: {e}")
        else:
            # Si no existe, la creamos para que el sistema esté listo
            os.makedirs(carpeta)
            print(f"La carpeta '{carpeta}' no existía, pero ha sido creada.")
    else:
        print("Operación cancelada. No se borró nada.")

if __name__ == "__main__":
    limpiar_sistema()