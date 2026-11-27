# Cóndor

**El agente gratis que espía a tu competencia y te dice cómo ganarle.**

[![Descargar](https://img.shields.io/badge/descargar-condor.zip-2b6ca3)](https://github.com/Fede-davic/condor/releases/latest/download/condor.zip)
[![Descargas](https://img.shields.io/github/downloads/Fede-davic/condor/total?label=descargas&color=17456d)](https://github.com/Fede-davic/condor/releases)
[![Licencia MIT](https://img.shields.io/badge/licencia-MIT-8fc1ea)](LICENSE)
[![Guía paso a paso](https://img.shields.io/badge/gu%C3%ADa-paso%20a%20paso-0b1520)](https://claude.ai/artifact/RUECXB3mbt7KagzPpi6MbG)

Le contás qué vendés, a cuánto y dónde. Cóndor encuentra a tus competidores y revisa 7 frentes: **su oferta, precios producto por
producto y promociones, anuncios activos (y desde cuándo), reseñas y quejas, redes, búsquedas en Google y movimientos**.
Te entrega un informe con cada dato y su link, y un **plan para ganarles esta semana**. Sirve para cualquier rubro, con
fuentes argentinas (Google Maps, Instagram, Mercado Libre, portales, apps de delivery y la Biblioteca de anuncios de Meta).

## Empezá en 1 minuto

| Dónde lo usás | Qué hacés |
| --- | --- |
| **claude.ai** (cualquier plan) | Bajá [condor.zip](https://github.com/Fede-davic/condor/releases/latest/download/condor.zip) → Customize → Skills → Upload a skill → «Usá Cóndor» |
| **Claude Code** | `/plugin marketplace add Fede-davic/condor` y `/plugin install condor@davic-systems` |
| **ChatGPT o Gemini** | Armá el pedido con tus datos en [la guía](https://claude.ai/artifact/RUECXB3mbt7KagzPpi6MbG) y pegalo |

![Portada del informe](docs/portada.png)

| Qué cambió desde la última vez | Precios comparados |
| --- | --- |
| ![Cambios](docs/cambios.png) | ![Precios](docs/precios.png) |

## Los 7 espías

| Espía | Qué trae |
| --- | --- |
| **Oferta** | Qué venden, su promesa, garantías, cómo te llevan de un anuncio a la venta y qué herramientas usan |
| **Precios** | Lo mismo de cada uno, uno al lado del otro: comisiones, promos, cuotas y cuánto subieron |
| **Anuncios** | Los anuncios que tienen prendidos en Meta, Google, TikTok y LinkedIn y **cuántos días lleva cada uno** |
| **Redes** | Seguidores, cuánto publican y los posteos que mejor les funcionaron |
| **Reseñas** | Nota, cantidad, qué elogian y **las quejas que se repiten** (lo que vos podés prometer) |
| **Búsqueda** | Quién aparece cuando tu cliente busca en Google, en Google Maps y en las respuestas de IA |
| **Movimientos** | Aperturas, lanzamientos, búsquedas laborales, notas y cambios en su web |

Después, un estratega lee todo y escribe: qué tan peligroso es cada competidor, cómo ganarle, oportunidades (cada
una con su evidencia) y un plan de acción ordenado por plazo.

## Instalación

### En Claude Code (recomendado)

```
/plugin marketplace add Fede-davic/condor
/plugin install condor@davic-systems
```


O a mano, copiando la skill a tu carpeta de skills:

```bash
git clone https://github.com/Fede-davic/condor.git
cp -r condor/skills/condor ~/.claude/skills/
```


En Windows (PowerShell): `Copy-Item -Recurse condor\skills\condor $HOME\.claude\skills\`

### En claude.ai (web o escritorio, cualquier plan)

1. Descargá **[condor.zip](https://github.com/Fede-davic/condor/releases/latest/download/condor.zip)** (no lo descomprimas).
2. **Settings → Capabilities** y prendé **Code execution and file creation** (en el menú nuevo: **Create and edit files**).
3. **Customize → Skills → + → Create skill → Upload a skill** y elegí `condor.zip`.
4. En un chat nuevo, pedile «Usá Cóndor» con tu negocio. Con **Claude in Chrome** (planes pagos) además entra a Google Maps y
   a la biblioteca de anuncios de Meta.

Pasos según la [ayuda oficial de Claude](https://support.claude.com/en/articles/12512180-using-skills-in-claude) (26/11/2026).

### Sin Claude (ChatGPT, Gemini, Perplexity Comet)

La guía con el pedido listo para copiar y los pasos de cada herramienta está en
**[la guía de Cóndor](https://claude.ai/artifact/RUECXB3mbt7KagzPpi6MbG)**.

En claude.ai no hay subagentes, así que Cóndor hace las 7 áreas una por una: tarda más, pero llega al mismo informe.

**Requisitos:** Python 3.8 o más (sin instalar nada extra) y búsqueda web.

**Opcional, para ver más:** un navegador conectado a Claude. Mirá la sección «Con navegador o sin navegador» más abajo.

## Cómo se usa

Abrí Claude y pedile, con tus palabras. Tres ejemplos:

> **Inmobiliaria:** Espiá a mi competencia. Tengo una inmobiliaria en Palermo, vendo y alquilo departamentos de 1 a 3
> ambientes. Cobro 3% de comisión de venta y el alquiler de un 2 ambientes sale unos $790.000.

> **Cafetería:** Usá Cóndor. Tengo una cafetería de especialidad en Nueva Córdoba, el flat white sale $4.300. Quiero
> saber cuánto cobran y qué anuncios tienen mis competidores.

> **Concesionaria:** Analizá a mi competencia. Soy concesionaria de autos usados en Rosario, trabajo con financiación
> propia. ¿Qué anuncian las otras y a qué precio publican?

Si ya le contás el rubro, la zona y los precios, no te pregunta nada y arranca. Si falta algo importante, te hace
**como mucho 5 preguntas**. Te muestra la lista de competidores y sigue sin frenar: si querés cambiar alguno, se lo
decís y lo corrige. Todo queda en `espia/<tu-negocio>/<fecha>/` y al final te abre `informe.html`.

El informe usa la paleta de DAVIC, se lee bien en el celular, y **cada dato lleva el link de donde salió**.

### Modo vigilancia

Si lo corrés de nuevo otro día, Cóndor compara contra la corrida anterior y arriba de todo aparece **«Qué cambió desde
la última vez»**: precios que subieron o bajaron, anuncios nuevos o apagados, notas de reseñas, seguidores y
movimientos nuevos. En Claude Code podés dejarlo programado cada semana con `/schedule`.

## Con navegador o sin navegador

Cóndor chequea primero si tiene un navegador, porque de eso depende cuánto te puede traer. En una prueba real con una
cafetería de Nueva Córdoba (26/11/2026), sin navegador trajo bien competidores, redes, notas de reseñas y algunos
precios, pero **no** trajo los anuncios, las quejas ni la mayoría de los precios.

**Con navegador** (Claude in Chrome, Playwright MCP o el del escritorio):

- **Quejas:** reseñas de Google Maps ordenadas por «Más bajas», con el navegador tuyo y tu sesión de Google (sin sesión
  Google muestra una vista limitada sin reseñas).
- **Anuncios:** biblioteca de anuncios de Meta (país AR, activos), con «En circulación desde el…» para saber cuántos días
  lleva cada uno.
- **Precios:** Google Maps y las apps de delivery (PedidosYa, Queresto, Vía País y Rappi dan 403 o vienen vacías sin
  navegador).

Probado el 26/11/2026: con navegador trae los anuncios activos de Meta con su fecha; Mercado Libre y las reseñas de Google Maps pueden necesitar el Chrome del usuario con su sesión (Claude in Chrome).

**Sin navegador**, Cóndor te avisa al empezar, en una frase, qué te va a traer y qué no. Las quejas las saca de
Tripadvisor, Restaurant Guru y las reseñas que muestre el buscador. De los anuncios te deja el link directo a la
biblioteca de Meta para que lo abras vos con un clic.

**Cómo conseguir un navegador** (solo estas dos vías están verificadas):

- **Claude in Chrome:** está en los planes pagos (Pro, Max, Ultra, Team y Enterprise). Guía oficial:
  <https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome>
- **Claude Code:** `claude mcp add playwright npx @playwright/mcp@latest` (hace falta Node 20 o más).
  Más datos: <https://github.com/microsoft/playwright-mcp>

## Ejemplo incluido

En [`skills/condor/ejemplo/propiedades-alero`](skills/condor/ejemplo/propiedades-alero) hay un espionaje completo de
una inmobiliaria de Palermo (Buenos Aires), con dos corridas (semana 1 y semana 2) para ver el modo vigilancia.
Abrí [`informe.html`](skills/condor/ejemplo/propiedades-alero/2026-11-23/informe.html) en el navegador para ver el resultado.

**Todo el ejemplo es inventado.** «Propiedades Alero» y sus 5 competidores (Vereda Norte Inmobiliaria, Cuadra Doce
Propiedades, Casa Chañar Inmuebles, Cerro Chico Inmuebles y Faro Sur Propiedades) son nombres de fantasía; los precios,
anuncios, reseñas y links son de ejemplo y no corresponden a ningún negocio real. Cualquier parecido es casualidad.

## Cómo funciona

```
tu negocio ──► Claude encuentra a la competencia ──► negocio.json
                                                        │
          ┌──────┬────────┬─────────┬───────┬─────────┬─┴────────┬─────────────┐
       oferta  precios  anuncios  redes  reseñas  búsqueda  movimientos   (7 espías en paralelo)
          └──────┴────────┴─────────┴───┬───┴─────────┴──────────┴─────────────┘
                                  datos/*.json  (cada dato con fuente y fecha)
                                        │
                     estratega ──► sintesis.json ──► armar_informe.py ──► informe.html
```

- `skills/condor/SKILL.md`: el agente principal, paso a paso.
- `skills/condor/referencias/agentes/`: las instrucciones de cada espía.
- `skills/condor/referencias/rubros.md`: dónde buscar a la competencia en cada rubro (incluye una sección de Argentina).
- `skills/condor/referencias/fuentes.md`: las fuentes públicas, cuáles se verificaron y cuáles bloquean la lectura automática.
- `skills/condor/scripts/huella.py`: saca de una web sus redes, su tecnología y si tiene píxeles de anuncios.
- `skills/condor/scripts/armar_informe.py`: valida que cada dato tenga fuente y arma el informe.
- `skills/condor/scripts/comparar.py`: compara dos corridas y detecta qué cambió.

## Reglas de juego

Espiar acá es **juntar lo que tu competencia ya hizo público**: sus webs, las bibliotecas oficiales de anuncios,
perfiles públicos, reseñas, notas y búsquedas laborales. Cóndor no inicia sesión con cuentas de otros, no crea cuentas
falsas, no se hace pasar por cliente, no salta captchas ni muros de pago y no copia datos personales de nadie. Cada
dato del informe tiene la URL de donde salió: si no tiene fuente, no entra.

## Licencia

MIT. Usala, adaptala y compartila.

---

Hecho por **Fede Davicino** · [DAVIC Systems](https://www.instagram.com/fededavicino.ia/): sistemas a medida e IA para pymes.
¿Querés que tu negocio responda, venda y cobre solo? Escribime **AUDITORÍA** en [Instagram](https://www.instagram.com/fededavicino.ia/).

Basado en Falcon de NodeStudio (MIT)
