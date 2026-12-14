# Verificación del paquete

- **Equipo físico (histórico):** el registro original acredita las acciones ejecutadas de las fases 08/09 y los MP4 medidos de la cámara. Consulta [limpieza](bloatware.md) y [cámara](camara.md).
- **Nueva herramienta:** cinco pruebas CLI pasaron en Linux con ADB simulado. Cubren inventario sin cambios, desactivación y restauración de ambos estados previos, rechazo de dos dispositivos/modelo equivocado/paquete fuera de lista/cancelación, rechazo de un paquete y restauración en otro dispositivo, y argumentos de cámara. Para repetirlas: `python3 -m unittest -v`. El simulador depende de un lanzador POSIX.
- **No probado:** ejecución de la nueva herramienta en un teléfono físico o Windows, compilaciones y modelos distintos, persistencia tras OTA, y cambio de la animación mediante un mecanismo admitido. No se midió una ganancia atribuible a cada app.
