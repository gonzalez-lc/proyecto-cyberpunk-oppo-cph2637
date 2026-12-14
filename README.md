# Proyecto Cyberpunk

> **La segunda vida de un OPPO Reno12 F 5G.** Días de pruebas, horas de frustración y una pregunta: ¿cuánto más le puedo sacar al teléfono que ya tengo?

[Descargar el ZIP](https://github.com/gonzalez-lc/proyecto-cyberpunk-oppo-cph2637/archive/refs/heads/main.zip) · [Limpiar apps de operador](docs/bloatware.md) · [Probar la cámara QHD60](docs/camara.md) · [Compartir un resultado](https://github.com/gonzalez-lc/proyecto-cyberpunk-oppo-cph2637/issues)

## Todo empezó porque quería ponerle iOS a un OPPO

Quería probar una idea exagerada a propósito: ¿y si pudiera ponerle iOS a este teléfono y demostrar que un equipo que ya lleva años en el mercado todavía tiene muchísimo que dar? Mi teléfono es un **OPPO Reno12 F 5G (CPH2637)** de Telcel, un Android de **gama media** que [OPPO presentó en México en agosto de 2024](https://www.prnewswire.com/mx/comunicados-de-prensa/oppo-introduce-a-los-usuarios-mexicanos-a-la-era-de-los-telefonos-con-ia-con-reno12-f-5g-y-reno12-5g-acompanados-de-los-earbuds-oppo-enco-air4-pro-302233404.html). Es la versión más accesible de los dos Reno12 5G presentados aquí, con un [MediaTek Dimensity 6300](https://www.oppo.com/mx/smartphones/series-reno/reno12-f-5g/specs/). No estaba trabajando con un gama alta recién salido de la caja.

Fueron días de leer registros y horas de volver a probar cosas que no daban resultado. El teléfono regresaba a ColorOS, el actualizador rechazaba el firmware de otra variante aunque coincidieran el modelo y la versión, y quitar apps del operador no quitaba la animación de Telcel. También perseguí los 120 fps en Honor of Kings hasta aceptar que, en mi prueba, el juego se quedaba alrededor de 60. Si ya pasaste por algo parecido, la [bitácora de lo que no funcionó](docs/bitacora.md) está ahí para ahorrarte esas vueltas.

No logré instalar iOS ni desbloquear el bootloader. Lo que sí logré fue más útil para el teléfono que uso todos los días: conservé ColorOS, retiré apps precargadas que no usaba y llegué a grabar con **la cámara original a 2560 × 1440 y cerca de 60 fps**. Lo que me convenció fue medir los archivos guardados: salieron **60.028 fps en HEVC** y **59.897 fps en AVC**. La ficha mexicana lista 1080p y 720p para el video trasero normal; QHD no aparece ahí. Es un resultado de mi equipo y mi compilación, no una promesa para todos los OPPO.

## Por qué lo comparto

Mi sospecha es que, a veces, a los fabricantes les conviene reservar funciones para modelos más caros y empujarnos a comprar otro equipo antes de sacarle todo el jugo al que tenemos. Esta prueba no dice por qué OPPO dejó QHD fuera de la ficha ni demuestra que todos los límites sean comerciales. Lo que sí me dejó claro es que vale la pena **medir lo que ya puede hacer tu teléfono antes de darlo por viejo**.

Por eso subí tanto los pasos útiles como los callejones sin salida. Si tienes un teléfono de otro operador o de otra marca, usa [el método para levantar tu propio inventario](docs/bloatware.md#punto-de-partida-para-otro-equipo-u-operador), no mi lista de paquetes. Si lo pruebas, cuéntanos qué funcionó y qué no. Un fallo bien documentado también le ahorra horas al siguiente.

## Qué trae la descarga

| Quiero… | Empieza aquí |
|---|---|
| Identificar apps precargadas y desactivar solo las que no uso | [Guía Telcel/Claro](docs/bloatware.md) y [script con restauración](cyberpunk.py) |
| Grabar y medir QHD60 con la cámara original | [Guía de cámara](docs/camara.md) |
| Entender qué pasó con el arranque, la ROM y el bootloader | [Bitácora](docs/bitacora.md) |
| Ver las mediciones y distinguir los FPS del juego de los Hz de pantalla | [Rendimiento](docs/rendimiento.md) |
| Comprobar qué se probó y reportar resultados | [Informe de pruebas](docs/pruebas.md) · [Plantilla de evidencia](docs/reportar.md) |

**Alcance.** La unidad probada conservó ColorOS **16.0.5.1301(EX01)** y el bootloader bloqueado. Se observó ColorOS en lugar de Telcel al encender, pero no fue consecuencia de quitar las apps. No hay un procedimiento de arranque reproducible incluido. El script nuevo pasó pruebas con ADB simulado; todavía falta validarlo de principio a fin en otro teléfono físico. El ZIP no incluye firmware, APK de terceros ni datos privados.
