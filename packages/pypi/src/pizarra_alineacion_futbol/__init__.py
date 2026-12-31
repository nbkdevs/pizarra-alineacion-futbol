from typing import Dict, List, Optional

SISTEMAS: Dict[str, Dict[str, object]] = {
    "4-3-3": {"def": 4, "med": 3, "del": 3, "perfil": "Ofensivo por bandas"},
    "4-4-2": {"def": 4, "med": 4, "del": 2, "perfil": "Equilibrado clásico"},
    "3-5-2": {"def": 3, "med": 5, "del": 2, "perfil": "Control del mediocampo"},
    "4-2-3-1": {"def": 4, "med": 5, "del": 1, "perfil": "Doble pivote y mediapunta"},
    "5-3-2": {"def": 5, "med": 3, "del": 2, "perfil": "Solidez defensiva y contragolpe"},
    "3-4-3": {"def": 3, "med": 4, "del": 3, "perfil": "Presión alta y amplitud"},
}

def listar_sistemas() -> List[str]:
    return list(SISTEMAS.keys())

def analizar_alineacion(sistema: str, edades: Optional[List[int]] = None) -> Dict[str, object]:
    if sistema not in SISTEMAS:
        raise ValueError(f"Sistema no soportado: {sistema}. Usa: {', '.join(listar_sistemas())}")
    cfg = SISTEMAS[sistema]
    d, m, f = int(cfg["def"]), int(cfg["med"]), int(cfg["del"])
    edad_media = None
    sub23 = 0
    veteranos = 0
    if edades:
        if len(edades) != 11:
            raise ValueError(f"Se esperaban 11 edades (1 portero + 10 campo), recibidas: {len(edades)}")
        if any(e < 15 or e > 48 for e in edades):
            raise ValueError("Todas las edades deben estar entre 15 y 48 años.")
        edad_media = round(sum(edades) / 11.0, 2)
        sub23 = sum(1 for e in edades if e <= 23)
        veteranos = sum(1 for e in edades if e >= 30)

    desviacion = abs(d - 4) * 7 + abs(m - 4) * 5 + abs(f - 2) * 6
    indice = max(40, min(100, 96 - desviacion))
    if edad_media is not None:
        indice = max(30, min(100, round(indice - abs(edad_media - 26.5) * 2.2)))

    return {
        "sistema": sistema,
        "porteros": 1,
        "defensas": d,
        "centrocampistas": m,
        "delanteros": f,
        "total_jugadores": 11,
        "perfil": cfg["perfil"],
        "distribucion_pct": {"defensa": round(d * 10.0, 1), "medio": round(m * 10.0, 1), "ataque": round(f * 10.0, 1)},
        "edad_media": edad_media,
        "sub23": sub23,
        "veteranos": veteranos,
        "indice_equilibrio": indice,
    }

def dibujar_campo(sistema: str) -> str:
    if sistema not in SISTEMAS:
        raise ValueError(f"Sistema no soportado: {sistema}")
    cfg = SISTEMAS[sistema]
    def linea(etq: str, n: int) -> str:
        toks = "  ".join(f"[{etq}{i+1}]" for i in range(n))
        pad = max(0, (38 - len(toks)) // 2)
        return "|" + " " * pad + toks + " " * max(0, 38 - pad - len(toks)) + "|"
    return "\n".join([
        "+--------------------------------------+",
        f"|        PIZARRA FUTBOL 11 ({sistema:<7})   |",
        "+--------------------------------------+",
        linea("DEL", int(cfg["del"])),
        "|                                      |",
        linea("MED", int(cfg["med"])),
        "|             ----------               |",
        linea("DEF", int(cfg["def"])),
        "|                                      |",
        linea("POR", 1),
        "+--------------------------------------+",
    ])
