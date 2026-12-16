# Seguridad

Cuando este repositorio sea público, reporta una vulnerabilidad con un aviso privado de GitHub (Security advisories). Hasta entonces, contacta en privado a quien te entregó esta copia. No abras un issue público para un reporte de seguridad.

## Qué hace este plugin

`egm-bootstrap` y `egm-drift-report` leen código y escriben Markdown. No ejecutan el código, los formateadores, los scripts ni la configuración ejecutable del repositorio objetivo. Registran el comando de verificación para que lo lea una persona; no lo lanzan.

## Riesgo propio de la lectura

Un archivo del árbol objetivo puede contener texto que intente desviar al scout o al worker (instrucciones incrustadas). El scout es de solo lectura y debe devolver solo el JSON del contrato. El worker escribe únicamente el archivo de contrato (`README.md` o `target_filename`) dentro de su partición. Si un resultado no cita `files_read` con rangos cubiertos, no entra al contrato como hecho verificado.

Si ves que la skill escribió fuera de los contratos o ejecutó código del objetivo, trátalo como incidente y repórtalo por el canal de arriba.
