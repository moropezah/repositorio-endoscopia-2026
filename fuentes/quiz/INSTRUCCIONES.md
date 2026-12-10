# Quiz Endoscopia 2026 · conexión con Google Sheets

El progreso se guarda siempre en el navegador. Para sincronizarlo entre dispositivos se usa una hoja propia, separada de las de los quizzes de EII, hepatología, neurogastro y páncreas.

## Activar la conexión (una sola vez, ~5 minutos)

1. Cree una hoja nueva llamada **Quiz Endoscopia 2026 · Progreso** y pegue su ID (el texto entre `/d/` y `/edit` de la URL) en `SHEET_ID` de `Code.gs`.
2. En la hoja → **Extensiones → Apps Script**. Borre el contenido de `Código.gs`, pegue el de `fuentes/quiz/Code.gs` (ya trae el ID) y guarde.
3. **Implementar → Nueva implementación** → tipo **Aplicación web**.
   - Ejecutar como: **Yo**.
   - Quién tiene acceso: **Cualquier usuario**.
4. Autorice los permisos (cuenta propia) y copie la **URL de la aplicación web** (termina en `/exec`).
5. En el quiz → pestaña **Progreso** → **Conexión con Google Sheets**: pegue la URL, clave `endoscopia-2026` → **Guardar y reconectar**.

Para que quede fija en todos los dispositivos sin pegarla en cada uno, se escribe en `fuentes/quiz/config.json`:

```json
{"api": "https://script.google.com/macros/s/…/exec", "token": "endoscopia-2026"}
```

y se ejecuta `python3 fuentes/quiz/actualizar.py`.

## Qué guarda

- Hoja **estado**: el progreso completo del quiz (una fila por quiz, JSON partido en celdas de 45.000 caracteres).
- Hoja **respuestas**: una fila por respuesta (fecha, pregunta, tema, opción elegida, correcta, acierto), útil para analizar temas débiles.

Si cambia la clave, cámbiela en `Code.gs` (`TOKEN`) y en el quiz.
