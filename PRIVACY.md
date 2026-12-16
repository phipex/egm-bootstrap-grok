# Privacidad

Este plugin no tiene servidor propio, ni telemetría, ni cuenta de usuario.

Las skills leen archivos del directorio que indiques y escriben contratos Markdown o un informe de drift en ese árbol. El anfitrión (Grok Build) envía al modelo el contenido que el agente lee, igual que en cualquier otra sesión. Este repositorio no recibe esa información.

No incluyas secretos, credenciales ni datos personales reales en el directorio que pases a la skill. El ejemplo de `examples/tiny-tree/` no contiene datos reales.
