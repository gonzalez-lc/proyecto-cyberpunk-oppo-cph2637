# Cámara original: QHD60 sin cambiar ColorOS

## Preparación

Se probó en OPPO Reno12 F 5G (CPH2637), ColorOS 16.0.5.1301(EX01), con la cámara principal trasera. En otro firmware la acción puede no existir o volver a un perfil inferior. Usa [ADB oficial](https://developer.android.com/tools/adb) con un equipo y computadora propios. La depuración USB no es root; autoriza solo tu computadora. No pegues la salida de `adb devices` en un issue: incluye un identificador.

1. Abre **Cámara → Video** normal. Anota los ajustes actuales. Selecciona **1080p y 60 fps**. Para la primera prueba, activa **Video de alta eficiencia** si aparece (HEVC).
2. Sal de la cámara. Desde la computadora confirma que `adb shell getprop ro.product.model` responde `CPH2637`. Si hay varios dispositivos conectados, desconecta los demás. Si tu unidad no coincide, detente.
3. Ejecuta esto con el teléfono en reposo, sin una grabación activa. Es la acción normal de apertura de la cámara que aceptó esa compilación, con una solicitud de perfil; no modifica archivos del sistema.

```text
adb shell am force-stop com.oplus.camera
adb shell am start -W -a com.oplus.action.VIDEO_CAMERA -p com.oplus.camera --ei android.intent.extra.videoQuality 11 --ei android.intent.extra.videoBitrate 25000000
```

4. Graba manualmente unos 10 segundos, con luz suficiente y un objeto en movimiento. Detén y verifica el **archivo recién grabado**: no selecciones automáticamente el último de todo el carrete si no coincide. Transfiere solo el clip de prueba.
5. Para probar AVC, desactiva **Video de alta eficiencia** y conserva los 60 fps del perfil de video normal antes de abrir la cámara de la misma manera. El historial obtuvo cerca de 50 Mb/s en AVC y cerca de 25 Mb/s en HEVC: **manda lo medido**, no el argumento de bitrate. No se necesita ni se recomienda reemplazar el APK de OPPO.

Si la actividad no aparece o la cámara falla, vuelve a abrirla desde su icono original y restaura los ajustes anotados. No persigas el error con otras actividades internas. Si aparece una alerta térmica, detén la prueba y deja enfriar el teléfono. Al terminar, revoca la computadora o apaga depuración USB si no la necesitas.

## Lee el archivo, no el rótulo

Con [FFprobe](https://ffmpeg.org/ffprobe.html) y FFmpeg instalados, desde la misma carpeta que el clip:

```text
ffprobe -v error -select_streams v:0 -count_frames -show_entries stream=codec_name,profile,width,height,avg_frame_rate,duration,bit_rate,nb_read_frames:stream_side_data=rotation -of json clip.mp4
ffmpeg -hide_banner -v error -xerror -i clip.mp4 -map 0:v:0 -an -fps_mode passthrough -enc_time_base demux -f null -
ffmpeg -hide_banner -v error -xerror -i clip.mp4 -map 0:v:0 -an -fps_mode passthrough -enc_time_base demux -f framemd5 clip.frames.md5
```

- Comprueba dimensiones, orientación, códec y promedio. Una rotación de 90° no cambia el perfil de captura. Usa el bitrate del **flujo de video**, no el total audio + video.
- Compara el último campo de las líneas de datos de `framemd5` (ignora las que empiezan con `#`). Los hashes distintos descartan cuadros decodificados idénticos; por sí solos no descartan interpolación o pequeños cambios de compresión. Los timestamps, el movimiento real y la duración efectiva de cuadro del sensor aportan controles separados.
- Si tomas un volcado de cámara mientras se graba, mantenlo local: puede incluir más datos de los que quieres compartir. Anota solo los campos necesarios y vincúlalos a la misma toma.

| Muestra histórica | MP4 | Evidencia adicional |
|---|---|---|
| HEVC | 2560 × 1440, 60.028 fps, 25.061 Mb/s, 665 cuadros decodificados distintos | Duración de cuadro del sensor 16.675 ms, HAL ~60 fps, zoom 1×, EIS desactivada en esa toma. Una prueba separada duró ~63 s; la solicitud de 60 Mb/s volvió a ~25 Mb/s. |
| AVC | 2560 × 1440, 59.897 fps, 50.024 Mb/s, 921 cuadros decodificados distintos | Dos intervalos de ~33 ms; la mayoría cerca de 16.67 ms. No certifica tomas largas ni superioridad visual sobre HEVC. |

## Perfiles, alternativas y límites

- QHD30 HEVC a 60 Mb/s se observó por una vía de captura distinta; no confundir **Mb/s** con **fps**. Abrir una acción genérica de captura no equivale a abrir la actividad de video normal; originalmente produjo otros perfiles, incluido 720p30.
- Se observó cámara lenta trasera de 720p a ~120 fps de **captura**; la cadencia de reproducción de cámara lenta es otra métrica. No se confirmaron 4K30, FHD120, HD240 frontal ni QHD60 HEVC a 60 Mb/s en la cámara original. Inicializar o alimentar el codificador con una prueba no demuestra que el sensor y la app sostengan ese modo.
- La app original tiene **Más → Alta resolución**. Se obtuvo una imagen de 8160 × 6144 (50.14 MP). Una captura ordinaria observada fue de 4080 × 3072 (12.53 MP). La diferencia de píxeles no es una medida directa de nitidez.
- Un acceso experimental llegó a abrir la cámara original en QHD incluso sin PC, pero seguía siendo un acceso separado. El candidato de modificación de la app original no quedó instalado ni era una solución validada para conservar un solo icono. Aquí solo se incluye la ruta ADB reproducible; el icono y los recursos de OPPO no se redistribuyen.

### Acceso descargable

`py .\cyberpunk.py camara` (Windows) o `python3 cyberpunk.py camara` (macOS/Linux) ejecuta los mismos comandos de apertura de esta guía, con controles de modelo y compilación. Si ADB no está en PATH, indica su ruta con `--adb` antes de `camara`. No graba ni valida el archivo automáticamente.
