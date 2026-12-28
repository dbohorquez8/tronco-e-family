<img src="docs/es/cover.webp" width="100%" alt="Tronco 'e Family. One trunk of a family. El corte de un tronco con dos hojas, junto a un árbol familiar en un computador y la ficha de una persona en un celular">

Cuéntale a Claude lo que sabes de tu familia. Busca el resto contigo y lo convierte en una página tuya.

**[Instalar](#instalar)** · **[Los datos de tu familia](#los-datos-de-tu-familia)** · **[In English](README.md)**

<sub>En costeño, "¡tronco 'e familia!" es tremenda familia. Y el tronco es también el del árbol.</sub>

## Todos en un árbol

Toca a alguien para seguir su línea y leer su vida, con la fuente de cada dato.

<img src="docs/es/tree.gif" width="100%" alt="El árbol de una familia inventada, que se acerca a un bisabuelo. Su ficha se abre con sus años, su historia y el documento de cada hecho">

## Un abanico para cada persona

Pon a cualquiera en el centro. Los espacios vacíos muestran a quién falta encontrar.

<img src="docs/es/fan.webp" width="100%" alt="Un abanico con Clara en el centro y cinco generaciones de ancestros alrededor, con un color para cada abuelo">

## La historia de un apellido

El mapa se mueve con cada capítulo. Se dibuja en tu computador, sin ningún servicio de mapas.

<img src="docs/es/story.webp" width="100%" alt="Un capítulo de una historia: en 1910 Pietro cruza el mar, con una línea de puntos en el mapa de Camogli a Buenos Aires">

## Lo que une a unos con otros

<img src="docs/es/facts.webp" width="100%" alt="Datos curiosos: los nombres que más se repiten, cuatro generaciones con las mismas herramientas y una máquina de coser que cruzó el mar">

## Dos idiomas, un botón

<img src="docs/languages.webp" width="100%" alt="La misma ficha en español y en inglés, con el documento que muestra de quién era papá">

## También en el celular

<img src="docs/es/phone.webp" width="100%" alt="El árbol, el abanico y una ficha en la pantalla de un celular">

<br>

## Cómo empieza

> **Tú:** Quiero hacer mi árbol familiar.
>
> **Claude:** Tú me cuentas lo que ya sabes y yo lo pongo en una página de una vez. Después buscamos documentos. ¿Empezamos?
>
> **Tú:** Sí. Soy Clara. Mi papá es Martín, y su papá era Ernesto, nacido en Buenos Aires hacia 1930.
>
> **Claude:** Aquí está tu primera página. Ahora buscaría el acta de nacimiento de Ernesto, porque ahí deberían estar sus papás.

Para ver una antes de empezar, pide **"Muéstrame un ejemplo de la página"**.

Por defecto te lleva a ti, a tus ancestros, y a tus hijos y nietos. Hermanos, tíos y primos entran si los pides.

## Instalar

**Claude, en la web o en el computador**

1. Abre **Customize > Plugins > Add > Add marketplace**.
2. Escribe `dbohorquez8/tronco-e-family`.
3. Busca Tronco 'e Family en la lista y agrégalo.

**Claude Code**

```
claude plugin marketplace add dbohorquez8/tronco-e-family
claude plugin install tronco-e-family@tronco-e-family
```

**Claude Duet:** agrégalo primero en Claude, en la web, con la misma cuenta. Si no te aparece, descarga este repositorio como zip, adjúntalo en el chat y escribe "Usa las instrucciones de este archivo para hacer mi árbol".

<details>
<summary>En otra parte, o sin código</summary>

<br>

Los skills son texto, y un solo archivo de Python arma la página: Python 3.8 o más nuevo, sin instalar nada y sin internet. Dale la carpeta a un asistente que pueda leer archivos y correrlo. Donde no se pueda correr código, Claude igual pregunta, investiga y guarda tus notas, y la página se arma después en otro lado.

</details>

<details>
<summary>Los siete skills</summary>

<br>

| Skill | Para qué |
|---|---|
| `start-family-tree` | Explica, pregunta y arma el proyecto |
| `find-records` | Dónde buscar, cómo leer un documento y cuándo creerle |
| `familysearch` | Abrir la cuenta gratis, buscar y sacar los datos |
| `tree-page` | La página: árbol, abanico, fichas y fotos |
| `surname-stories` | Opcional: la historia de cada apellido |
| `story-maps` | Opcional: el mapa de esas historias |
| `curious-facts` | Opcional: lo que une a unos con otros |

</details>

## Los datos de tu familia

- **La página es un archivo tuyo.** No llama a ningún servicio de afuera. Tú decides dónde ponerla.
- **No trae contraseña.** Quien la abra puede leer todo, también los nombres de familiares vivos.
- **FamilySearch es un sitio aparte,** con su propia cuenta y sus propias condiciones.
- **¿Trabajas dentro de una copia de este repositorio?** El `.gitignore` deja por fuera la carpeta `family-tree/` y los nombres de siempre (`family.json`, `notes.md`, `photos/`, `.ged`, la página terminada), pero no reconoce un archivo con otro nombre. Mira `git status` antes de cada commit, o ten a tu familia en una carpeta fuera de esta.

Tu icono, tus colores, tus botones o tu servidor van en la carpeta de tu familia, sin cambiar el código: [your-own-site.md](skills/tree-page/references/your-own-site.md).

## Licencia

MIT, menos las fotos, las letras y los mapas, que conservan la suya: [CREDITS.md](CREDITS.md).

La familia de estas imágenes es inventada. **Sus nueve caras de hoy están hechas con IA y no son de nadie.** Las ocho fotos antiguas son reales, de personas desconocidas y de dominio público.
