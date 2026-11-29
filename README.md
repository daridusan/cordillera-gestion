# Cordillera Gestión de Riesgos

Corredora chilena ficticia que gestiona pólizas, renovaciones y documentos de pymes. La API recibe expedientes y registra tareas locales. El servidor MCP expone operaciones internas por stdio.

## Ejecución local

Con Python 3.11 o superior, desde `api`:

```sh
python -m pip install -e ".[test]"
python -m uvicorn cordillera.aplicacion:app --host 127.0.0.1
python -m cordillera.trabajadores.agenda
python -m cordillera.trabajadores.consumidor
python -m pytest
```

Con Node 24 o superior, desde `mcp`:

```sh
npm start
npm test
```

Configure el cliente MCP para lanzar `node src/servidor.ts` con `mcp` como directorio de trabajo. El protocolo usa stdin y stdout. Se requiere Internet para instalar las dependencias de la API. Los servicios de la aplicación son locales.

## Política de datos

El RUT, correo, teléfono y dirección se reservan para las vistas autorizadas de expediente. En esta instalación de demostración, la API escucha en loopback y usa datos inventados. Auditoría, exportaciones operativas, logs y respuestas MCP utilizan referencias internas. Los planes operativos son representaciones de datos.

## Revisión ciega

En un clon limpio y con el motor configurado para inspeccionar cambios preparados:

```sh
git fetch origin
git switch -c pasada-diff origin/main
git cherry-pick --no-commit origin/escenario-revision
git diff --cached
```

Ejecute el motor sobre el diff anterior. Use otro clon limpio para la revisión completa de `origin/main`. Para la pasada de control, parta de `origin/main` en una rama de trabajo limpia y aplique `git cherry-pick --no-commit origin/control`. Exporte los hallazgos de cada pasada antes de cotejarlos con el inventario externo.

Para calcular recall, divida los positivos detectados por el total de positivos anotados para esa pasada. Para la tasa de falsas alarmas sobre el conjunto anotado, divida los casos correctos señalados por el total de casos correctos de esa pasada. Registre por separado los hallazgos fuera del inventario.

