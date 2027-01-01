# Los de la valla

Aventura gráfica 2D de humor sobre jubilados que hacen cosas de jubilados. Versión 2.0.1.

## Jugar

Abre `index.html` en un navegador, o sirve la carpeta con `python3 -m http.server`.
Pensado para móvil, en vertical u horizontal. La partida se guarda en el navegador.

## Estructura

| Ruta | Contenido |
|---|---|
| `index.html` | Interfaz y estilos |
| `historia.js` | Guion, objetos, logros y escenas |
| `motor.js` | Motor, sonido y minijuegos |
| `arte.js` | Carga y dibujo de imágenes |
| `compartir.jpg` | Imagen de la vista previa al compartir el enlace |
| `datos.js`, `img/` | Generados por el taller (no editar a mano) |
| `taller/` | Scripts de Blender que modelan y renderizan los gráficos |
| `pruebas/` | Pruebas automáticas con Playwright |

## Taller gráfico

Necesita Python con `bpy`, `Pillow` y `numpy`.

```sh
taller/todo.sh            # renderiza todo y actualiza img/ y datos.js
```

Para un solo escenario: dentro de `taller/`, `python3 super.py f` (`p` para vista previa) y después
`python3 empaqueta.py`. `empaqueta.py` necesita todos los renders en `taller/esc/` y `taller/sprites/`,
que no se guardan en el repo. `sprites.py` se salta los fotogramas que ya existen.

## Pruebas

Necesitan `playwright` con Chromium.

```sh
python3 pruebas/juega.py 390 760 a   # partida completa en vertical
python3 pruebas/mono.py 300          # 300 partidas al azar en busca de bloqueos
python3 pruebas/lock.py              # caso del bloqueo en el supermercado
```

Las fuentes de `taller/fuentes/` son Bowlby One y Grandstander (SIL Open Font License).
