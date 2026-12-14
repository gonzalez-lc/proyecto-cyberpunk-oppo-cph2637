# Proyecto Cyberpunk · OPPO Reno12 F 5G (CPH2637)

Bitácora de un equipo mexicano con **ColorOS 16.0.5.1301(EX01)** y bootloader bloqueado. Empezamos pensando en cambiar de sistema y terminamos conservando ColorOS. Lo más útil fue grabar QHD a ~60 fps con la cámara original, sin instalar otra ROM ni escribir en particiones del sistema.

**Descarga:** [ZIP del repositorio](https://github.com/gonzalez-lc/proyecto-cyberpunk-oppo-cph2637/archive/refs/heads/main.zip). Incluye [la guía de limpieza Telcel/Claro](docs/bloatware.md), [el script de inventario, desactivación, restauración y cámara](cyberpunk.py) y [el informe de pruebas](docs/pruebas.md).

**Para empezar:** [reproduce y verifica QHD60](docs/camara.md). Si llegaste buscando una ROM, quitar la marca de operador o forzar 120 fps, lee primero [qué no funcionó](docs/bitacora.md) y [cómo se midió el rendimiento](docs/rendimiento.md).

| Resultado | Alcance |
|---|---|
| QHD 2560 × 1440, ~60 fps HEVC, ~25 Mb/s | Confirmado en un MP4 y contrastado con el sensor y el codificador. |
| QHD 2560 × 1440, ~60 fps AVC/H.264, ~50 Mb/s | Confirmado en otro MP4. Dos intervalos largos aislados; no implica cadencia perfecta. |
| Alta resolución fotográfica de 50.14 MP | Se confirmó el tamaño de salida. No demuestra 50 MP de detalle óptico ni por sí solo el modo del sensor. |
| ColorOS sustituyó visualmente a Telcel al arrancar | Observación del propietario en su unidad. No es liberación SIM ni migración de firmware. |
| Pantalla de 120 Hz; Honor of Kings cerca de 60 fps | Métricas distintas. No se consiguió un modo de 120 fps en ese juego. |
| iOS, ROM alternativa o desbloqueo del bootloader | No se consiguieron. Este repositorio no los ofrece. |

Es la experiencia de una unidad y una compilación, no una garantía para otras variantes. No incluye firmware, APK de terceros, capturas personales, trazas completas, protocolos para saltarse controles ni un instalador que modifique todo de golpe. Mantén copia de seguridad, no toques Verified Boot ni protecciones térmicas y no apliques recetas pensadas para otro modelo.

Si reportas un resultado, usa la [plantilla de evidencia](docs/reportar.md). Los datos del caso original están resumidos; los archivos privados no forman parte del repositorio.
