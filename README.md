# JisusDev File Studio

Aplicación web hecha con Python y Streamlit para importar archivos seleccionados por el usuario, consultar sus metadatos y visualizar su contenido en binario, hexadecimal o texto.

## Funciones
- **File Access:** selecciona archivos desde tu dispositivo mediante el selector de archivos.
- **My Files:** biblioteca temporal de los archivos importados durante la sesión, con búsqueda, metadatos, descarga y eliminación.
- **Binary Viewer:** muestra el contenido binario, hexadecimal y texto, además del tamaño, tipo MIME, extensión y hash SHA-256.
- **Exportación:** descarga el archivo original o la vista binaria.

## Ejecutar localmente
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Publicar
Puedes desplegarlo en Streamlit Community Cloud conectando este repositorio y seleccionando `app.py` como archivo principal.

## Privacidad
La aplicación solo recibe los archivos que el usuario selecciona explícitamente. Los archivos se mantienen en la sesión de la aplicación y no se suben automáticamente a este repositorio. Evita importar archivos privados en una instancia pública.

## Limitaciones
Un navegador o una aplicación web no puede leer silenciosamente todo el almacenamiento del dispositivo. El usuario debe seleccionar los archivos que desea importar.