import argparse, json, sys
from . import analizar_alineacion, dibujar_campo, listar_sistemas

def main() -> None:
    p = argparse.ArgumentParser(description="Validador y analizador táctico de alineaciones de fútbol 11")
    p.add_argument("--sistema", default="4-3-3", choices=listar_sistemas())
    p.add_argument("--edades", default="", help="11 edades separadas por coma")
    args = p.parse_args()
    edades = [int(x.strip()) for x in args.edades.split(",") if x.strip()] if args.edades else None
    try:
        res = analizar_alineacion(args.sistema, edades)
        print(dibujar_campo(args.sistema))
        print(json.dumps(res, indent=2, ensure_ascii=False))
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
