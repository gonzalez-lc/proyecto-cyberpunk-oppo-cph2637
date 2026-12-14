# Limpieza selectiva de apps de operador · CPH2637 México

Evidencia histórica: un OPPO Reno12 F 5G con ColorOS **16.0.5.1301(EX01)**, usuario principal (0) y bootloader bloqueado. **No uses esta lista en otro aparato, otro operador u otra compilación como receta.** Los identificadores restantes están en [cyberpunk.py](../cyberpunk.py), agrupados y sin selección automática.

## Qué ocurrió en el equipo original

| Paquete o grupo | Resultado observado |
|---|---|
| `com.telcel.contenedor`, `com.speedymovil.wire`, `com.telcel.imk`, `com.rbt.android` | El registro los marcó ausentes para el usuario 0 después de la fase 08. Confirma el nombre visible en tu teléfono: no deduzcas el producto por el identificador. |
| `com.dla.android` (Claro Video), `com.clarodrive.android` (Claro Drive), `com.globalhitss.claro.pay` (Claro Pay) | Ausentes tras fase 08. Si usas suscripciones, archivos en la nube o servicios de pago, déjalos instalados. |
| `com.gameloft.android.gdc` (Claro Juegos en la unidad) | Desinstalación aceptada y verificación posterior sin ese identificador. |
| `com.claro.claromusica.latam` | Candidato identificado, pero no se corroboró que esa ID exacta se retirara. Solo figura en el inventario. |
| Meta auxiliar, Amazon App Manager, Shopping, Temu, 1Weather y juegos de la lista | La fase 08 registró esos paquetes ausentes; no significa retirar Facebook o Messenger personales. |
| `com.dti.amx` | Distribuidor comercial; el informe final de Cyberpunk V2 lo reportó retirado. No implica que otros distribuidores se hayan eliminado o que no reaparezca. |
| Shelf y tienda de temas | La operación fue rechazada; no hay paso alternativo aquí. El buscador nativo se reactivó. |
| Bóveda Calculator Vault | Se retiró solo tras confirmar que no había archivos que conservar; se excluye del script. |

Fase 08: **27 ausentes de 28 objetivos**. Fase 09: **5 de 6**, incluida la limpieza de dos lectores duplicados. Verified Boot reportó `green` en los cortes. Los reportes muestran menos espacio utilizado entre tomas; no aíslan cuánto aportó cada app ni demuestran una mejora de FPS, batería o estabilidad tras una OTA.

## Usar la descarga

1. Haz copia de tus datos. Descarga [Android Platform Tools](https://developer.android.com/tools/releases/platform-tools) y usa Python 3.9 o posterior. Habilita temporalmente depuración USB y autoriza solo tu computadora. Desconecta cualquier otro Android. Los ejemplos usan el lanzador `py` de Windows; en macOS/Linux usa `python3`.
2. Desde PowerShell, en la carpeta del ZIP extraído:

   ```powershell
   py .\cyberpunk.py --adb "C:\ruta\platform-tools\adb.exe" inventario
   ```

   Si tu ADB está en PATH, omite `--adb` y su ruta. El inventario solo lee la lista del usuario principal y muestra coincidencias conocidas.
3. Verifica en Ajustes el nombre y uso de la app. Desactiva **una sola** app que no uses. El script exige confirmar el cambio y guarda su estado antes de tocarla. Ejemplo con Claro Video:

   ```powershell
   py .\cyberpunk.py --adb "C:\ruta\platform-tools\adb.exe" desactivar com.dla.android --respaldo .\claro-video.json
   ```

4. Comprueba llamadas, SMS, datos móviles, notificaciones, cámara, Play Store y ajustes. Reinicia cuando puedas hacerlo sin interrumpir una llamada o trabajo y vuelve a verificar. Si algo falla, restaura antes de probar otro paquete:

   ```powershell
   py .\cyberpunk.py --adb "C:\ruta\platform-tools\adb.exe" restaurar .\claro-video.json
   ```

   Guarda el JSON localmente. Es un respaldo **del estado del paquete**, no de sus datos. Al acabar apaga la depuración si no la necesitas.

### Desactivar frente a retirar para el usuario principal

La prueba histórica de las fases 08/09 usó la forma estándar documentada de ADB, `adb shell pm uninstall --user 0 PAQUETE`, y comprobó después la ausencia con `adb shell pm list packages --user 0`. Esa acción puede borrar datos; **no está automatizada**. Si necesitas retirar una app, prefiere Ajustes → Aplicaciones → Desinstalar cuando exista. En ADB, solo considera un paquete identificado, respaldado, no necesario y previamente probado desactivado. Si Android rechaza la operación, detente.

En una app preinstalada, retirarla de un usuario no borra su APK de la imagen de fábrica. Si el sistema aún conserva el paquete y lo admite, `adb shell cmd package install-existing --user 0 PAQUETE` puede volver a registrarlo; no recupera datos borrados. Una app de tienda puede requerir reinstalación desde su fuente oficial. Consulta la [referencia oficial de ADB](https://developer.android.com/tools/adb) y la [referencia del gestor de paquetes de Android](https://android.googlesource.com/platform/frameworks/base/+/main/services/core/java/com/android/server/pm/PackageManagerShellCommand.java).

### Animación y tono Telcel

En el aparato original, el propietario vio **ColorOS** en lugar de **Telcel** al encender. Eliminar las apps de marca no provocó ese cambio por sí solo. Tampoco se confirmó que el cambio visual sobreviviera una OTA. No fue liberación SIM ni cambio de firmware. No se incluyen archivos de arranque ni el método interno que accedía a una función protegida; si el equipo no permite el cambio desde Ajustes, consulta a [OPPO México](https://www.oppo.com/mx/contact/). El tono de llamada se puede cambiar por separado en Ajustes → Sonido; eso no modifica la animación.

## Punto de partida para otro equipo u operador

1. Registra marca, modelo exacto, región/operador y compilación; no publiques número de serie, IMEI, cuentas ni logs completos. Para el primer corte, usa **solo lectura**: `adb shell getprop ro.product.model`, `adb shell getprop ro.build.display.id`, `adb shell pm list packages -3 --user 0` y `adb shell pm list packages -s --user 0`.
2. Construye tu propia lista. Asocia el nombre en Ajustes con el identificador usando una ficha oficial si existe. Distingue entretenimiento, tienda y promociones de telefonía, aprovisionamiento del operador, emergencias, administración, seguridad, pagos, actualizaciones y dependencias de la cámara. No toques estos últimos. Una marca o el prefijo de un paquete no bastan para clasificarlo.
3. Anota el estado inicial e identifica cómo revertir **antes** de hacer una prueba. Usa la opción Deshabilitar de Ajustes, cuando exista. Si no puedes verificar la función del paquete o Android rechaza el cambio, consérvalo; no vayas a buscar otro mecanismo para forzarlo.
4. Una app a la vez: prueba funciones, reinicio y restauración. En una actualización de sistema, vuelve a partir del inventario. No consideres una mejora de rendimiento sin pruebas comparables.
5. Comparte en [Issues](https://github.com/gonzalez-lc/proyecto-cyberpunk-oppo-cph2637/issues): modelo, operador, compilación, paquete, función, resultado antes/después, prueba funcional y restauración. Marca **confirmado / rechazado / no verificado**. Los resultados negativos también cuentan.
