# Rendimiento: qué midió cada prueba

| Área | Observación del caso | No demuestra |
|---|---|---|
| Panel | 1080 × 2400; 120 Hz observado fuera del juego. Solicitar 120 Hz no lo sostuvo en toda la prueba. | 120 fps de una aplicación. |
| Honor of Kings | Fases 08 y 09: ~59.79 y ~58.82 fps efectivos, panel a 60 Hz durante esas muestras. El propietario confirmó que el juego ofrecía como máximo 60 fps en su configuración. | Beneficio de cambiar refresco ni límite universal del hardware. |
| Táctil | Fase 10: ~179 Hz de eventos observados durante ~8 s. | Máximo físico de muestreo o latencia pantalla a toque. |
| Temperatura | Fase 17: ~60 a ~26 fps en una sesión que también llegó a alerta térmica severa y cambió de modo. No es un experimento que aísle causalidad. | Que convenga desactivar el control térmico o atribuir toda la caída a un ajuste. |
| ART | Cuatro apps de la prueba pasaron de `verify` a `speed`, con costo de almacenamiento. | Menor latencia o mejor batería sin pruebas antes/después. |
| Fluidez del sistema | Se observaron escalas de ventana y transición de 0.5× a 0.25×, con respaldo local. | Menor latencia táctil física, más fps, impacto en batería o persistencia tras OTA. |
| GPU, RAM, audio, NPU y almacenamiento | Se inventariaron servicios y modos; en varios puntos solo hubo trazas, configuraciones o acceso denegado. | Un incremento global de rendimiento o una habilitación de hardware. |

### Protocolo útil para otras unidades

1. Anota compilación, ajustes gráficos del juego, estado de carga y temperatura inicial. En uso real, conserva el límite admitido por el juego y comprueba que llamadas, notificaciones, cámara y actualizaciones siguen funcionando.
2. Compara dos sesiones equivalentes: mismo brillo y escenario, cambia un único ajuste y deja enfriar entre ellas. Anota FPS de la capa del juego, refresco activo del panel y tiempos de cuadro. Si capturas una traza con [Perfetto](https://perfetto.dev/docs/), no publiques la traza cruda.
3. Si quieres transiciones más breves usa los controles **Opciones de desarrollador** que existan en tu compilación y guarda primero sus valores. Una animación más breve cambia la sensación, no el hardware. Vuelve a los valores anteriores si no te gusta.
4. No uses listas masivas de apps para desactivar. En el proyecto se llegó a desactivar y volver a habilitar el buscador nativo; una reducción puntual de CPU o RAM no justifica dejar inactivo un componente que necesitas.
5. Ante alertas térmicas o fallos funcionales, detén, deja enfriar y revierte solo el ajuste modificado. No alteres límites térmicos ni controles de integridad.
