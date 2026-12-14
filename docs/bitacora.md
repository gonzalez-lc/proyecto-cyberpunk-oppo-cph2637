# Bitácora: lo que vale la pena no repetir

El proyecto tuvo tres etapas superpuestas: investigar una ROM distinta, resolver qué podía hacerse con el bootloader bloqueado y optimizar ColorOS bajo ese límite. La confusión que más tiempo costó fue tratar cada bloqueo como si fuera el mismo.

| Pregunta | Qué mostró el caso | Decisión |
|---|---|---|
| ¿Es iOS o se instaló otra ROM? | Es un OPPO con Android y ColorOS. La línea de reemplazo no llegó a arrancar otro sistema. | Conservar ColorOS; no presentar prototipos o temas como sistema operativo. |
| ¿Otro operador o la liberación SIM desbloquean el bootloader? | Son controles diferentes. El equipo regresó a ColorOS en la prueba de arranque y no se confirmó un Fastboot utilizable ni un desbloqueo autorizado. En una auditoría posterior se registró bootloader bloqueado, Verified Boot Green y SELinux Enforcing. | No repetir flashes, no intercambiar imágenes entre modelos ni suponer que otro CPH o región tiene el mismo flujo. |
| ¿Mismo CPH, versión y certificado bastan para instalar otra OTA? | No. La copia se verificó por hash, pero el actualizador local rechazó el paquete libre. El registro no demuestra que llegara al motor de instalación ni identifica la causa exacta. La variante comercial era distinta. | No cambiar nombre de paquetes ni intentar saltarse controles; usar solo la ruta aprobada para la variante. |
| ¿Recovery o una SIM distinta despersonalizan? | Recovery se revisó sin una vía confirmada y no hubo cambio observado con la SIM. Desactivar apps de marca no quitó la animación. Alterar un selector no produjo el efecto buscado; se restauró. | No insistir ni borrar datos para resolver un cambio visual. |
| ¿Se quitó la marca Telcel? | El propietario confirmó que el arranque pasó a decir **ColorOS**. Fue un cambio visual en esa unidad, no un cambio de canal, un desbloqueo SIM ni una reinstalación. Apagado, segundo reinicio y persistencia tras una actualización no quedaron acreditados por separado. | Para otros equipos consulta [soporte oficial de OPPO](https://www.oppo.com/mx/contact/). No se publica el mecanismo interno ni herramientas que acceden a rutas protegidas. |
| ¿Cambiar el color de la animación se consiguió? | Los archivos personalizados se prepararon y se verificó la copia, pero la escritura a la ubicación protegida fue denegada. No se registró carga al arrancar. | No contar nada que solo se generó o copió como si ya estuviera aplicado. |
| ¿Una cámara alternativa hereda todo lo que hace OPPO Camera? | Camera2 expuso capacidades distintas al flujo del fabricante; la prueba de una app alternativa no demostró equivalencia en ISP, modos o calidad. | Mantener la cámara original; validar el archivo final de cada perfil. |

### Punto de partida seguro

Para identificar tu unidad se pueden consultar estas propiedades sin modificar el teléfono:

```text
adb shell getprop ro.product.model
adb shell getprop ro.build.version.release
adb shell getprop ro.build.version.incremental
adb shell getprop ro.boot.flash.locked
adb shell getprop ro.boot.verifiedbootstate
```

Un valor vacío es **sin dato**, no un desbloqueo; un único indicador no sustituye una comprobación del modelo y la compilación. Para actualizaciones o recuperación consulta [OPPO México](https://www.oppo.com/mx/rom/) y los principios de [Verified Boot de Android](https://source.android.com/docs/security/features/verifiedboot). Este proyecto no instala firmware ni toca el módem.
