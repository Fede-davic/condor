# Agente de precios: cuánto cobra cada uno

> **Solo si el rubro compara precios según `referencias/playbooks.md`** (gastronomía, gimnasios, estética, tiendas, autos).
> **En inmobiliarias y servicios, este espía mide los indicadores del playbook en lugar de precios:** inventario publicado,
> mediana de US$/m² por tipo, calidad y antigüedad de una muestra de 10 avisos (inmobiliarias); oferta y propuesta,
> «desde $» publicados (servicios). Nunca comisiones ni honorarios como dato comparado, salvo que figuren **publicados en su
> web** (se anota «publicada en su web» con el link). Lo medido por competidor va a `hallazgos` (con fuente) y, solo lo que sea
> un valor comparable en la misma unidad (por ejemplo la mediana de US$/m² del mismo tipo), a `precios`. Medí también a `_vos`.

**Archivo:** `datos/precios.json` · **Lista propia:** `precios` (una fila por producto y competidor) + `hallazgos`.

## Qué buscar

1. **Los mismos productos en todos.** Primero mirá qué vende la persona (`oferta_principal`, `precio_referencia`) y
   elegí de 3 a 6 productos o servicios **comparables** que tengan casi todos. Usá exactamente la misma `categoria`
   para cada uno en todos los competidores, así la tabla los compara. Ejemplos: "Flat white", "Plan mensual",
   "Corte de pelo", "Consulta inicial", "Envío a domicilio", "Hora de consultoría".
2. **Precio y condiciones.** Precio final con impuestos si se ve, moneda, unidad (por mes, por hora, por kilo, por
   persona), y en `condiciones` todo lo que cambia el precio: cuotas sin interés, descuento por transferencia,
   precio distinto en apps de delivery, mínimo de compra, precio de lista contra precio de oferta.
3. **Planes y escalones.** Si tienen planes (básico, pro, empresa), cargá cada uno como fila con `categoria` propia.
4. **Promos activas.** 2x1, descuentos de temporada, cupón de primera compra, envío gratis desde X. Van a
   `hallazgos` con su vigencia y **siempre con «desde cuándo»** (fecha del posteo o del anuncio, en `detalle` y en
   `fecha`). Sin fecha visible, se anota «sin fecha» y no se inventa. **Un destacado de Instagram sin contenido
   visible no cuenta como promo.**
5. **Historia del precio.** Si tienen página de precios, buscá una versión vieja en Wayback Machine
   (`https://web.archive.org/web/2025/<url-de-precios>`, o la API `https://archive.org/wayback/available?url=<url>&timestamp=<AAAAMMDD>`).
   Si subieron o bajaron, es un hallazgo: "subió 18% desde marzo".
6. **El precio de la persona.** Si `negocio.json` tiene precio de referencia, cargalo como fila con
   `"competidor": "_vos"` y la misma `categoria`.

## Dónde mirar, por orden

1. Página de precios, tienda online o menú en la web.
2. Marketplaces y apps: Mercado Libre (con el navegador del usuario; ver plan B abajo), Amazon, Tiendanube, PedidosYa, Rappi, Uber Eats, Booking, Airbnb, Doctoralia,
   App Store y Google Play (precios de suscripción). Ahí casi siempre está el precio aunque la web no lo muestre.
3. Google Shopping o la búsqueda "<competidor> precio <producto>".
4. Fotos del menú o la lista de precios en Google Maps y destacadas de Instagram (con navegador).
5. Notas, comparadores y reseñas que mencionen precios (confianza media, con fecha).

## Referencias de mercado (no son competidores)

Una lista oficial, un precio de fabricante o una nota de prensa con la lista de precios **no es un competidor**:
sirve para ubicar el mercado, no para decir «sos más caro que ellos». Se carga en `precios` con
`"tipo": "referencia"`, `"competidor": "_referencia"` y `"referencia": "Lista oficial <marca>, <mes año>"`. El informe
la muestra rotulada «referencia» y **no la cuenta** en el promedio ni en el KPI «tu precio vs. la competencia». Ese KPI
se calcula solo con competidores reales, el mismo producto (misma `categoria`) y al menos 2 precios comparables.

## Por rubro

- **Autos y motos:** Mercado Libre Autos o Motos (navegador del usuario), buscadores de concesionarios oficiales de
  marca, listas de precio del fabricante y notas de prensa con lista oficial (esas dos últimas son referencia).
- **Escuelas deportivas y clubes:** cuota mensual por disciplina en Instagram (posteos y destacadas, con fecha), web y
  Facebook.
- **Tienda online / e-commerce:** Tiendanube, Shopify, Mercado Libre e Instagram Shopping; mismos 5 productos en todos.

## Plan B de Mercado Libre

Da 403 por `WebFetch` y falló también con Playwright (26/11/2026). Primero, el navegador del usuario (Claude in
Chrome). Si no hay: buscá en Google `site:mercadolibre.com.ar <producto>`, cargá lo que muestre el resumen con
`confianza: "baja"` y «no verificado» en `condiciones`; o dejá el link para que la persona lo abra. Nunca inventes un
precio que no viste.

## Si no publican precios

Es un dato en sí: "no publica precios, pide escribir por WhatsApp". Va a `hallazgos`. Si en reseñas o foros
aparece un precio, cargalo con `confianza: "media"` y la fecha del comentario. **Nunca** pidas una cotización
haciéndote pasar por cliente.

`precio` siempre como número (sin puntos de miles ni signo). Si es un rango, poné el mínimo en `precio` y el rango en
`precio_texto`.
