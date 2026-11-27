#!/usr/bin/env python3
"""Valida una corrida del espía y arma informe.html.

Uso:
    python armar_informe.py espia/<negocio>/<fecha> --validar     solo revisa los datos
    python armar_informe.py espia/<negocio>/<fecha>               revisa y arma informe.html
    python armar_informe.py <carpeta> --salida otro.html          con otro nombre
    python armar_informe.py <carpeta> --forzar                    arma aunque haya errores

La carpeta tiene negocio.json, datos/<area>.json, sintesis.json y, opcional, cambios.json.
Si un área se partió en varios archivos (precios-1.json, precios-2.json) los junta.
"""
import html as htmllib
import json
import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

if hasattr(sys.stdout, "reconfigure"):  # consola de Windows
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

AQUI = Path(__file__).resolve().parent
PLANTILLA = AQUI.parent / "plantilla" / "informe.html"
AREAS = ["oferta", "precios", "anuncios", "redes", "resenas", "busqueda", "movimientos"]
LISTAS = {  # área -> listas propias que llevan competidor + fuente
    "oferta": ["ofertas"],
    "precios": ["precios"],
    "anuncios": ["anuncios", "bibliotecas"],
    "redes": ["perfiles"],
    "resenas": ["reputacion"],
    "busqueda": ["busquedas"],
    "movimientos": ["movimientos"],
}
CAMPO_FUENTE = {"perfiles": "url", "bibliotecas": "url"}
NUMEROS = {"precios": ["precio"], "reputacion": ["nota", "cantidad", "escala"], "perfiles": ["seguidores", "publicaciones_por_semana"],
           "bibliotecas": ["activos"]}


def leer_json(ruta):
    try:
        return json.loads(Path(ruta).read_text(encoding="utf-8-sig"))
    except json.JSONDecodeError as e:
        raise SystemExit(f"ERROR: {ruta} no es JSON válido (línea {e.lineno}, columna {e.colno}): {e.msg}")


def cargar_corrida(carpeta):
    carpeta = Path(carpeta)
    if not (carpeta / "negocio.json").exists():
        raise SystemExit(f"ERROR: no encuentro {carpeta / 'negocio.json'}")
    negocio = leer_json(carpeta / "negocio.json")
    areas = {}
    for archivo in sorted((carpeta / "datos").glob("*.json")) if (carpeta / "datos").exists() else []:
        datos = leer_json(archivo)
        area = datos.get("area") or archivo.stem.split("-")[0]
        if area not in areas:
            areas[area] = datos
            continue
        destino = areas[area]  # área partida en varios archivos: se juntan las listas
        for k, v in datos.items():
            if isinstance(v, list):
                destino.setdefault(k, []).extend(v)
            elif k == "resumen" and v:
                destino["resumen"] = (destino.get("resumen", "") + " " + v).strip()
    sintesis = leer_json(carpeta / "sintesis.json") if (carpeta / "sintesis.json").exists() else None
    cambios = leer_json(carpeta / "cambios.json") if (carpeta / "cambios.json").exists() else None
    return {"negocio": negocio, "areas": areas, "sintesis": sintesis, "cambios": cambios}


MONEDA_OK = re.compile(r"[A-Z$%]{1,5}")
DUENO = "dicho por el dueño"
TLD_FALSOS = {"local", "localhost", "internal", "intranet", "lan", "invalid", "test", "home", "corp"}


def es_url(v):
    """Solo http(s) con un dominio real: con punto, que no sea localhost, una IP ni un .local inventado."""
    if not isinstance(v, str) or not v.startswith(("http://", "https://")):
        return False
    host = (urlparse(v).hostname or "").lower().rstrip(".")
    if "." not in host or re.fullmatch(r"[\d.]+", host):
        return False
    return host.rsplit(".", 1)[-1] not in TLD_FALSOS


def fuente_ok(v, competidor):
    """Fuente válida: una URL real, o «dicho por el dueño» (sin link) para los datos propios (_vos)."""
    if competidor == "_vos" and isinstance(v, str) and v.strip().lower() == DUENO:
        return True
    return es_url(v)


def fuente_debil(v):
    """True si la fuente es solo una búsqueda de Google o de Maps (no prueba el dato)."""
    if not es_url(v):
        return False
    u = urlparse(v)
    host, ruta = (u.hostname or "").lower(), u.path.lower()
    es_google = host.startswith("google.") or ".google." in host or host == "google.com"
    return es_google and (ruta.startswith("/search") or ruta.startswith("/maps/search"))


def meses_de_antiguedad(fecha, hoy):
    try:
        d = date.fromisoformat(str(fecha)[:10])
        return (hoy - d).days / 30.4
    except ValueError:
        return None


def validar(corrida):
    errores, avisos = [], []
    neg = corrida["negocio"]
    comps = neg.get("competidores") or []
    if not neg.get("negocio", {}).get("nombre"):
        errores.append("negocio.json: falta negocio.nombre")
    if not neg.get("fecha"):
        errores.append("negocio.json: falta fecha")
    if not comps:
        errores.append("negocio.json: no hay competidores")
    ids = set()
    for c in comps:
        if not c.get("id") or not c.get("nombre"):
            errores.append(f"negocio.json: competidor sin id o nombre: {c}")
        elif c["id"] in ids:
            errores.append(f"negocio.json: id repetido: {c['id']}")
        ids.add(c.get("id"))
        if c.get("tipo") not in ("directo", "indirecto", "referente"):
            avisos.append(f"negocio.json: {c.get('id')} tiene tipo '{c.get('tipo')}' (directo, indirecto o referente)")
    validos = ids | {"_vos", "_referencia"}  # _referencia: lista oficial, fabricante o prensa (solo en precios, tipo "referencia")
    try:
        hoy = date.fromisoformat(str(neg.get("fecha"))[:10])
    except ValueError:
        hoy = date.today()

    for area in AREAS:
        if area not in corrida["areas"]:
            avisos.append(f"datos/{area}.json: falta (esa sección no va a salir en el informe)")
    for area, datos in corrida["areas"].items():
        if area not in AREAS:
            avisos.append(f"datos: área desconocida '{area}' (se ignora)")
            continue
        for i, h in enumerate(datos.get("hallazgos") or []):
            donde = f"datos/{area}.json hallazgos[{i}]"
            if h.get("competidor") not in validos:
                errores.append(f"{donde}: competidor '{h.get('competidor')}' no está en negocio.json")
            if not fuente_ok(h.get("fuente"), h.get("competidor")):
                errores.append(f"{donde}: fuente inválida {h.get('fuente')!r} en “{str(h.get('titulo'))[:60]}” "
                               f"(tiene que ser un link http(s) con dominio real; lo del dueño va como «{DUENO}»)")
            elif fuente_debil(h.get("fuente")):
                avisos.append(f"{donde}: fuente débil (solo una búsqueda de Google o Maps): {h.get('fuente')}")
        for lista in LISTAS[area]:
            for i, f in enumerate(datos.get(lista) or []):
                donde = f"datos/{area}.json {lista}[{i}]"
                if lista == "busquedas":
                    if not f.get("consulta"):
                        errores.append(f"{donde}: falta consulta")
                    for j, r in enumerate(f.get("resultados") or []):
                        if r.get("competidor") not in validos | {None}:
                            errores.append(f"{donde}.resultados[{j}]: competidor '{r.get('competidor')}' no existe")
                        if r.get("url") and not fuente_ok(r.get("url"), r.get("competidor")):
                            errores.append(f"{donde}.resultados[{j}]: url inválida {r.get('url')!r}")
                    continue
                if f.get("competidor") not in validos:
                    errores.append(f"{donde}: competidor '{f.get('competidor')}' no está en negocio.json")
                campo = CAMPO_FUENTE.get(lista, "fuente")
                if not fuente_ok(f.get(campo), f.get("competidor")):
                    errores.append(f"{donde}: {campo} inválida {f.get(campo)!r} (link http(s) con dominio real; "
                                   f"lo del dueño va como «{DUENO}»)")
                if fuente_debil(f.get(campo)):
                    avisos.append(f"{donde}: fuente débil (solo una búsqueda de Google o Maps, no la página del dato): {f.get(campo)}")
                if f.get("fecha"):
                    m = meses_de_antiguedad(f["fecha"], hoy)
                    if m is not None and m > 6:
                        avisos.append(f"{donde}: dato viejo ({f['fecha']}); el informe lo rotula «viejo ({f['fecha']})»")
                for n in NUMEROS.get(lista, []):
                    v = f.get(n)
                    if v is not None and not isinstance(v, (int, float)):
                        errores.append(f"{donde}: '{n}' tiene que ser número, no {v!r}")
                if lista == "precios" and f.get("moneda") is not None and not (
                        isinstance(f["moneda"], str) and MONEDA_OK.fullmatch(f["moneda"])):
                    errores.append(f"{donde}: 'moneda' tiene que ser un texto corto como ARS, USD o % (no {f['moneda']!r})")
                if lista == "precios":
                    if f.get("tipo") not in (None, "referencia"):
                        avisos.append(f"{donde}: tipo '{f.get('tipo')}' no existe (solo «referencia», para listas oficiales, fabricante o prensa)")
                    if f.get("competidor") == "_referencia" and f.get("tipo") != "referencia":
                        errores.append(f"{donde}: competidor '_referencia' pide \"tipo\": \"referencia\"")
                if lista == "reputacion" and f.get("cantidad") is None:
                    avisos.append(f"{donde}: reseña sin cantidad (nota sin saber cuántas reseñas la sostienen)")
                if lista == "reputacion" and f.get("escala") is not None and isinstance(f["escala"], (int, float)) \
                        and not isinstance(f["escala"], bool) and f["escala"] <= 0:
                    errores.append(f"{donde}: 'escala' tiene que ser mayor que 0")
                if lista == "anuncios" and not f.get("activo_desde"):
                    avisos.append(f"{donde}: sin activo_desde (es lo que dice si el anuncio funciona)")
                if lista == "anuncios" and f.get("publico") not in (None, "propietarios", "compradores", "inquilinos", "otro"):
                    avisos.append(f"{donde}: publico '{f.get('publico')}' no existe (propietarios, compradores, inquilinos u otro)")

    s = corrida["sintesis"]
    if s is None:
        avisos.append("sintesis.json: falta (el informe sale sin conclusiones ni plan)")
    else:
        for c in s.get("competidores") or []:
            if c.get("id") not in ids:
                errores.append(f"sintesis.json: competidor '{c.get('id')}' no está en negocio.json")
            a = c.get("amenaza")
            if a is not None and a not in (1, 2, 3, 4, 5):
                errores.append(f"sintesis.json: amenaza de {c.get('id')} tiene que ser 1 a 5")
        for i, o in enumerate(s.get("oportunidades") or []):
            if not o.get("evidencia"):
                errores.append(f"sintesis.json oportunidades[{i}]: sin evidencia no es oportunidad")
        if not s.get("plan"):
            avisos.append("sintesis.json: falta plan de acción")
        validar_tablero(s.get("tablero"), errores)
    if not (neg.get("negocio", {}).get("linea_propia") or []):
        avisos.append("negocio.json: falta negocio.linea_propia (la medición del dueño con los indicadores de su rubro; sin ella no hay comparación)")
    return errores, avisos


def validar_tablero(tablero, errores):
    """El tablero son los 4 indicadores del rubro (referencias/playbooks.md): entre 3 y 4, cada uno con tu valor y fuente."""
    if not isinstance(tablero, list) or not (3 <= len(tablero) <= 4):
        n = len(tablero) if isinstance(tablero, list) else 0
        errores.append(f"sintesis.json: 'tablero' tiene que tener entre 3 y 4 indicadores del rubro (tiene {n}); ver referencias/playbooks.md")
        return
    for i, t in enumerate(tablero):
        donde = f"sintesis.json tablero[{i}]"
        if not isinstance(t, dict):
            errores.append(f"{donde}: tiene que ser un objeto con indicador, vos, competencia, lectura y fuentes")
            continue
        for campo in ("indicador", "vos", "competencia", "lectura"):
            v = t.get(campo)
            if not isinstance(v, str) or not v.strip():
                errores.append(f"{donde}: falta '{campo}'" + (" (si no se publica, poné «no publicado»)" if campo == "vos" else ""))
        fuentes = t.get("fuentes") if t.get("fuentes") is not None else t.get("fuente")
        fuentes = [fuentes] if isinstance(fuentes, str) else fuentes
        if not isinstance(fuentes, list) or not fuentes:
            errores.append(f"{donde}: falta la fuente ('fuentes': lista de links o 'fuente': un link) de “{str(t.get('indicador'))[:50]}”")
        else:
            for u in fuentes:
                if not es_url(u):
                    errores.append(f"{donde}: fuente inválida {u!r} (link http(s) con dominio real)")


def contar(corrida):
    fuentes, datos = set(), 0
    for area, d in corrida["areas"].items():
        for h in d.get("hallazgos") or []:
            datos += 1
            fuentes.add(h.get("fuente"))
        for lista in LISTAS.get(area, []):
            for f in d.get(lista) or []:
                datos += 1
                fuentes.add(f.get(CAMPO_FUENTE.get(lista, "fuente")))
                for r in f.get("resultados") or []:
                    fuentes.add(r.get("url"))
    fuentes.discard(None)
    fuentes = {u for u in fuentes if es_url(u)}  # «dicho por el dueño» no cuenta como fuente con link
    return datos, len(fuentes)


def main():
    args = sys.argv[1:]
    if not args or args[0].startswith("--"):
        print(__doc__)
        sys.exit(1)
    carpeta = Path(args[0])
    corrida = cargar_corrida(carpeta)
    errores, avisos = validar(corrida)
    datos, fuentes = contar(corrida)

    print(f"{corrida['negocio'].get('negocio', {}).get('nombre', '?')}: {len(corrida['negocio'].get('competidores', []))} competidores, "
          f"{len(corrida['areas'])} áreas, {datos} datos, {fuentes} fuentes")
    for a in avisos:
        print("  aviso: " + a)
    for e in errores:
        print("  ERROR: " + e)

    if "--validar" in args:
        print("Todo en orden." if not errores else f"{len(errores)} errores para corregir.")
        sys.exit(1 if errores else 0)
    if errores and "--forzar" not in args:
        print(f"No armo el informe: hay {len(errores)} errores. Corregilos o usá --forzar.")
        sys.exit(1)

    salida = carpeta / (args[args.index("--salida") + 1] if "--salida" in args else "informe.html")
    paquete = dict(corrida, estadisticas={"datos": datos, "fuentes": fuentes})
    incrustado = json.dumps(paquete, ensure_ascii=False).replace("</", "<\\/").replace("<!--", "<\\!--")
    html = PLANTILLA.read_text(encoding="utf-8")
    if "/*__DATOS__*/null" not in html:
        raise SystemExit("ERROR: la plantilla no tiene el marcador /*__DATOS__*/null")
    html = html.replace("/*__DATOS__*/null", incrustado, 1)
    titulo = f"Tu competencia · {corrida['negocio'].get('negocio', {}).get('nombre', '')} · {corrida['negocio'].get('fecha', '')}"
    if "<title>Cóndor</title>" not in html:
        raise SystemExit("ERROR: la plantilla no tiene <title>Cóndor</title>")
    html = html.replace("<title>Cóndor</title>", f"<title>{htmllib.escape(titulo)}</title>", 1)
    salida.write_text(html, encoding="utf-8")
    print(f"Listo: {salida.resolve()}")


if __name__ == "__main__":
    main()
