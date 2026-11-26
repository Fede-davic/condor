# Fuentes públicas y cómo leerlas

Todas son públicas y gratuitas. Las que dicen **navegador** se cargan con JavaScript: con `WebFetch` se ven vacías.

## Fuentes argentinas: qué se verificó (26/11/2026)

Cada URL se probó con `WebFetch` el 26/11/2026. "Carga" quiere decir que respondió con contenido; "bloquea" que
devolvió 403 o vacío a la lectura automática (no quiere decir que esté caída: con un navegador conectado se abre).

| Fuente | URL | Resultado | Cómo usarla |
| --- | --- | --- | --- |
| Argenprop, buscador de inmobiliarias | `https://www.argenprop.com/inmobiliarias` | Carga | Buscador de anunciantes, ordenable por cantidad de inmuebles publicados o por nombre. Para ver los avisos de cada una, navegador |
| deConcesionarias | `https://www.deconcesionarias.com.ar/` | Carga | Sistema de gestión para concesionarias (stock, clientes, WhatsApp, publicación en más de 20 canales). Sirve para ver qué ofrece y a qué precio el que le vende software al rubro |
| Rappi Argentina | `https://www.rappi.com.ar/` | Carga, pero vino vacío en una prueba con una cafetería | Links a restaurantes y tiendas; los precios de cada local no se vieron sin navegador |
| Biblioteca de anuncios de Meta (página oficial) | `https://transparency.meta.com/researchtools/ad-library-tools` | Carga | Explica la biblioteca pública de anuncios de Meta. La búsqueda en sí (`facebook.com/ads/library`) da **403 por `WebFetch`**, pero **abre con navegador** y muestra los anuncios activos |
| Instagram | `https://www.instagram.com/<usuario>` | **Abre con `WebFetch` sin sesión (26/11)** | Perfil público de cada competidor: seguidores y posteos. La home (`instagram.com/`) solo muestra el ingreso |
| Linktree | `https://linktr.ee/<usuario>` | Sirve | Links de la bio: carta, WhatsApp, reservas |
| Restaurant Guru | `https://restaurantguru.com/` | Sirve | Notas, cantidad de reseñas y a veces la carta con precios |
| Tripadvisor | `https://www.tripadvisor.com.ar/` | Sirve | Notas y reseñas legibles. Suelen mostrar lo positivo: para las quejas, Google Maps con navegador |
| Google Maps | `https://www.google.com/maps` | Carga vacía (JavaScript) | **Navegador** (probado con Playwright): abre la ficha; ordenar reseñas por «más baja» para las quejas. Con `WebFetch` no se ven resultados ni reseñas |
| Zonaprop | `https://www.zonaprop.com.ar/` | **Bloquea (403)** | Navegador o el link directo de cada aviso |
| Mercado Libre y Mercado Libre Autos | `https://www.mercadolibre.com.ar/` · `https://autos.mercadolibre.com.ar/` | **Bloquea (403)** | Navegador. No se agregan más URLs hasta poder abrirlas |
| PedidosYa | `https://www.pedidosya.com.ar/` | **Bloquea (403) sin navegador** | Navegador |
| Queresto | `https://www.queresto.com/` | **Bloquea (403) sin navegador** | Navegador |
| Vía País | `https://www.viapais.com.ar/` | **Bloquea (403) sin navegador** | Navegador |

Resumen de la prueba real (cafetería en Nueva Córdoba, 26/11/2026, sin navegador): trajeron bien Instagram,
Tripadvisor y Restaurant Guru; no trajeron la biblioteca de Meta (403), PedidosYa, Queresto ni Vía País (403) ni Rappi
(vacío). Con Playwright, Google Maps abre la ficha y la biblioteca de Meta muestra los anuncios activos.

Regla del repositorio: una fuente nueva entra a esta tabla solo si se abrió con `WebFetch` y se anotó la fecha.

## Anuncios

| Fuente | URL | Cómo |
| --- | --- | --- |
| Biblioteca de anuncios de Meta | `https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=<PAIS>&q=<nombre>&search_type=keyword_unordered&media_type=all` | **Navegador** o Apify (por `WebFetch` da 403). Muestra fecha de inicio, plataformas y versiones de cada anuncio |
| Centro de transparencia de Google Ads | `https://adstransparency.google.com/?region=<PAIS>&domain=<dominio>` | **Navegador**. Búsqueda, YouTube y Display, con primera y última vez visto |
| Biblioteca de anuncios de TikTok | `https://library.tiktok.com/ads` | **Navegador**. Solo anuncios mostrados en Europa |
| TikTok Creative Center (anuncios destacados por rubro) | `https://ads.tiktok.com/business/creativecenter/inspiration/topads/pc/es` | **Navegador**. Sirve para ver qué funciona en el rubro |
| Biblioteca de anuncios de LinkedIn | `https://www.linkedin.com/ad-library/search?accountOwner=<nombre>` | `WebFetch` o navegador |

## Web, oferta y tecnología

| Fuente | Cómo |
| --- | --- |
| Su web | `WebFetch` de home, servicios, precios, nosotros, preguntas frecuentes |
| HTML crudo | `curl -sL -A "Mozilla/5.0" <url>` o `scripts/huella.py <url>` |
| Mapa del sitio | `<dominio>/sitemap.xml` (y `sitemap_index.xml`): todas sus páginas, a veces con fecha |
| Wayback Machine | `https://archive.org/wayback/available?url=<url>&timestamp=<AAAAMMDD>` devuelve la copia más cercana; después `WebFetch` de esa copia. Sirve para ver precios y promesas de hace meses |

`huella.py` detecta: Shopify, Tiendanube, WooCommerce, WordPress, Wix, Webflow, Squarespace, VTEX, Magento,
Hotmart, Kajabi, Meta Pixel, TikTok Pixel, Google Ads, Google Analytics, Google Tag Manager, Hotjar, Clarity,
HubSpot, Klaviyo, Mailchimp, Intercom, WhatsApp, Calendly, Mercado Pago, Stripe, PayPal y más.

## Precios

Su web y tienda, Linktree de su bio, Mercado Libre, Amazon, Google Shopping, apps de delivery (PedidosYa, Rappi, Uber Eats), Booking y
Airbnb, App Store y Google Play, Doctoralia, portales inmobiliarios. Fotos de menú en Google Maps (navegador).

## Redes

| Red | Cómo |
| --- | --- |
| Instagram | `WebFetch` del perfil (abre sin sesión, 26/11), búsqueda web del perfil (seguidores y posteos), Apify "Instagram Profile Scraper" o navegador. Sin sesión se ve poco |
| TikTok | `WebFetch` de `https://www.tiktok.com/@<usuario>`, Apify "TikTok Profile Scraper" o navegador |
| YouTube | `WebFetch` del canal y de `/videos`; la búsqueda muestra suscriptores |
| LinkedIn de empresa | `WebFetch` de `https://www.linkedin.com/company/<usuario>` (seguidores, empleados, publicaciones) |
| Facebook | Página pública con navegador; la biblioteca de anuncios muestra también datos de la página |

## Reseñas

Google Maps (búsqueda web para nota y cantidad; navegador ordenando por «más baja», o Apify "Google Maps Reviews
Scraper", para leer las quejas), Tripadvisor y Restaurant Guru (sin navegador, pero suelen mostrar solo lo positivo),
Trustpilot (`https://www.trustpilot.com/review/<dominio>`), Mercado Libre, TripAdvisor, Booking, G2, Capterra,
App Store, Google Play, Doctoralia, Reclame Aqui, Reddit (`site:reddit.com "<nombre>"`), foros del rubro.

## Movimientos

Noticias (buscador, "<nombre>" con el año), LinkedIn Jobs (`site:linkedin.com/jobs "<nombre>"`), Indeed,
Computrabajo, Bumeran, ZonaJobs, InfoJobs, su página de empleos, Crunchbase, sus redes (anuncios de aperturas),
registros de marcas del país, portales de licitaciones públicas.

## Apify (opcional)

Si el MCP de Apify está conectado: `search-actors` con lo que necesitás ("facebook ads library", "instagram profile",
"tiktok profile", "google maps reviews"), elegí el actor con más usuarios y buena nota, leé el esquema con
`fetch-actor-details` y corré lotes chicos (los competidores juntos en una sola corrida). Cada corrida gasta créditos.
