<img src="docs/es/cover.webp" width="100%" alt="Tronco 'e Family. One trunk of a family. El corte de un tronco con dos hojas, junto a un árbol familiar en un computador y la ficha de una persona en un celular">

Tronco 'e Family es un plugin para Claude. Te ayuda a buscar a tus ancestros y arma una página con tu árbol familiar.

En la costa Caribe de Colombia, *¡tronco 'e familia!* quiere decir tremenda familia. Y tronco es también el del árbol.

[Read in English](README.md)

## La página

En el **Árbol**, toca a una persona para leer su vida. Cada dato dice de dónde salió.

<img src="docs/es/tree.gif" width="100%" alt="El árbol de una familia inventada, que se acerca a un bisabuelo. Su ficha se abre con sus años, su historia y el documento de cada hecho">

El **Abanico** muestra los ancestros de una persona. Los huecos son los que faltan por encontrar.

<img src="docs/es/fan.webp" width="100%" alt="Un abanico con Clara en el centro y cinco generaciones de ancestros alrededor, con un color para cada abuelo">

Las **Historias** siguen un apellido por el mapa. Los **Datos curiosos** muestran lo que varios familiares tienen en común, como un nombre que se repite. Las dos partes son opcionales.

<img src="docs/es/story.webp" width="100%" alt="Un capítulo de una historia: en 1910 Pietro cruza el mar, con una línea de puntos en el mapa de Camogli a Buenos Aires">

La página sirve en computador y en celular, en español y en inglés.

## Instalar

**Claude en la web o en el computador**

1. Abre **Customize > Plugins > Add > Add marketplace**.
2. Escribe `dbohorquez8/tronco-e-family`.
3. Agrega Tronco 'e Family desde la lista.

**Claude Code**

```
claude plugin marketplace add dbohorquez8/tronco-e-family
claude plugin install tronco-e-family@tronco-e-family
```

**Claude Duet**

Agrega primero el plugin en la web, con la misma cuenta. Si Duet no lo encuentra, descarga este repositorio como zip y adjúntalo en el chat.

**Otros agentes**

El plugin está hecho y probado para Claude. Probablemente también funcione bien con otros agentes que puedan leer archivos y correr Python 3.8 o más nuevo. Dales esta carpeta.

## Empezar

Escribe "Quiero hacer mi árbol familiar". Claude te pregunta qué sabes y con eso arma la primera página. Después te ayuda a buscar documentos, casi siempre en FamilySearch, que es gratis pero pide una cuenta.

En el árbol van tú, tus ancestros, tus hijos y tus nietos. Si quieres a otros familiares, pídele a Claude que los agregue.

Si prefieres ver una muestra antes, escribe "Muéstrame un ejemplo de la página".

## Privacidad

La página es un archivo y tú decides dónde ponerla. **No tiene contraseña.** Cualquiera que la abra puede leer todo, hasta los nombres de los familiares vivos.

Si trabajas en una copia de este repositorio, guarda los archivos de tu familia en una carpeta llamada `family-tree`. Git la ignora.

## Licencia

MIT. Las fotos, las letras y los mapas tienen sus propias licencias, que están en [CREDITS.md](CREDITS.md).

La familia de las imágenes es inventada. Las caras de hoy se hicieron con IA. Las fotos antiguas son de personas reales, y no se sabe cómo se llamaban.
