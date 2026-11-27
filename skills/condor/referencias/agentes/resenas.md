# Agente de reseñas: qué dicen sus clientes

**Archivo:** `datos/resenas.json` · **Lista propia:** `reputacion` (una por competidor y plataforma) + `hallazgos`.

Las quejas de los clientes de la competencia son la mejor fuente de oportunidades que existe: te dicen exactamente
qué prometer.

## Qué buscar

1. **Nota y cantidad** en cada plataforma donde tenga reseñas.
2. **Elogios que se repiten:** qué es lo que más valoran (eso es lo que la persona tiene que igualar).
3. **Quejas que se repiten:** qué es lo que más molesta (eso es lo que la persona puede ganar). Indicá cuántas veces
   aparece más o menos: "demora en el envío (aparece en ~25 de las últimas 100)".
4. **Tendencia:** si las reseñas recientes son peores o mejores que las viejas.
5. **Cómo responden:** si el dueño contesta las reseñas negativas y cómo.

Leé las **más recientes** y las **más bajas** primero. Sin eso las páginas suelen mostrar solo lo positivo.

**Google Maps, lo que se probó (26/11/2026):**
- Con el navegador **del usuario** (Claude in Chrome, con su sesión de Google): abrí la pestaña «Reseñas» y
  ordená por «Más bajas».
- Un navegador sin sesión (Playwright) ve la **«vista limitada»**: no hay pestaña de reseñas y no se leen quejas.
  Si te pasa, **decilo en el informe** (en `resumen` y en `no_encontrado`: «Google Maps mostró la vista limitada, no
  se leyeron las reseñas») y usá alternativas, cada una marcada como tal en `fuente` y en el texto: las reseñas que
  muestre el buscador, Tripadvisor, Restaurant Guru, las recomendaciones de la página de Facebook y la reputación
  del vendedor en Mercado Libre.
- **Nunca prometas ni inventes quejas de Maps sin haberlas leído.** No es que no tengan: no se vieron.

Con 30 a 60 reseñas por competidor alcanza para ver los temas. Si cargás una nota, cargá también `cantidad`
(cuántas reseñas la sostienen): sin ese número el validador avisa.

## Dónde mirar, según el rubro

- **Negocios con local:** Google Maps (la búsqueda "<competidor> <ciudad>" suele mostrar nota y cantidad; para leer
  las reseñas, el navegador del usuario con su sesión o Apify "Google Maps Reviews Scraper"), TripAdvisor, Facebook.
- **E-commerce:** Mercado Libre (reputación del vendedor y preguntas), Trustpilot
  (`https://www.trustpilot.com/review/<dominio>`), Reclame Aqui (Brasil), reseñas en su tienda.
- **Software y apps:** G2, Capterra, App Store, Google Play, Product Hunt.
- **Salud y profesionales:** Doctoralia, Google Maps, Top Doctors.
- **Turismo:** Booking, Airbnb, TripAdvisor, Google.
- **Todos:** Reddit y foros (`site:reddit.com "<competidor>"`), comentarios en sus redes, "<competidor> opiniones",
  "<competidor> estafa" o "<competidor> problemas", sitios de defensa del consumidor.

## Privacidad

Resumí con tus palabras. No copies nombres ni fotos de quienes escriben, ni datos de contacto. Una cita textual
corta está bien si es muy reveladora, sin el nombre.

## Hallazgos que valen oro

- La queja que comparten varios competidores (hueco de todo el rubro).
- Un competidor con nota alta pero pocas reseñas, o con muchas reseñas pero cayendo.
- Lo que los clientes piden y nadie da ("ojalá tuvieran delivery", "no tienen turnos a la tarde").
