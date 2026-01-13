import struct
import globales as gb

def encriptar_clave(clave_original):
    clave_nueva = ""
    for caracter in clave_original:
        clave_nueva += chr(ord(caracter) + 2)
    return clave_nueva

def validar_reglas_seguridad_clave(clave_texto, pos=0, mayus=False, minus=False, num=False, esp=False):
    especiales = ["*", "=", "%", "_"]
    if len(clave_texto) < 6: return False, "La clave es muy corta (mínimo 6)"
    if len(clave_texto) > 10: return False, "La clave es muy larga (máximo 10)"
    
    for i in range(10):
        if clave_texto.count(str(i)) > 3:
            return False, f"No puedes repetir el número {i} más de 3 veces"

    if pos == len(clave_texto):
        if not mayus: return False, "Debe tener al menos una MAYÚSCULA"
        if not minus: return False, "Debe tener al menos una MINÚSCULA"
        if not num:   return False, "Debe tener al menos un NÚMERO"
        if not esp:   return False, "Falta un carácter especial (*, =, %, _)"
        return True, ""
    
    car = clave_texto[pos]
    if 'A' <= car <= 'Z': mayus = True
    elif 'a' <= car <= 'z': minus = True
    elif car.isdigit(): num = True
    elif car in especiales: esp = True
    return validar_reglas_seguridad_clave(clave_texto, pos + 1, mayus, minus, num, esp)

def validar_campo_especifico(indice, valor):
    valor = valor.strip()
    if indice == 0: 
        if len(valor) < 7: return False, "Cédula inválida (mínimo 7 dígitos)"
        return True, ""
    elif indice == 1: 
        if len(valor) < 4: return False, "Nombre muy corto (mínimo 4 letras)"
        return True, ""
    elif indice == 2: 
        if valor.upper() not in ['M', 'F']: return False, "Debes poner M o F"
        return True, ""
    elif indice == 3: 
        partes = valor.split("/")
        if len(partes) != 3: return False, "Usa el formato DD/MM/AAAA"
        try:
            d, m, a = int(partes[0]), int(partes[1]), int(partes[2])
            if d < 1 or d > 31: return False, "Día inválido (1-31)"
            if m < 1 or m > 12: return False, "Mes inválido (1-12)"
            if a < 1950 or a > 2026: return False, "Año entre 1950 y 2026"
        except: return False, "La fecha debe ser numérica"
        return True, ""
    elif indice == 4: 
        v_low = valor.lower()
        if "@" not in v_low: return False, "Al correo le falta el @"
        if not (v_low.endswith("@gmail.com") or v_low.endswith("@hotmail.com")):
            return False, "Solo @gmail.com o @hotmail.com"
        return True, ""
    elif indice == 5: 
        return validar_reglas_seguridad_clave(valor)
    return True, ""