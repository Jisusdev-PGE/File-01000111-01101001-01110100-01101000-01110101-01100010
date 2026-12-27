import streamlit as st
from pathlib import Path
import hashlib
import mimetypes
from datetime import datetime

st.set_page_config(page_title="JisusDev File Studio", page_icon="🗂️", layout="wide")

st.markdown("""
<style>
.stApp { background: #0b1020; color: #eef2ff; }
section[data-testid="stSidebar"] { background: #111a2e; }
div[data-testid="stMetric"] { background: #141f35; border: 1px solid #293754; padding: 14px; border-radius: 12px; }
.hero { padding: 22px; border-radius: 16px; margin-bottom: 18px; background: linear-gradient(120deg,#182744,#24204a); border: 1px solid #34476b; }
.muted { color: #aab7d0; }
code { color: #8ee7ff !important; }
</style>
""", unsafe_allow_html=True)

st.title("🗂️ JisusDev File Studio")
st.caption("Python edition · Upload, inspect, and view file data")
st.markdown("""
<div class="hero">
<h3>Tu biblioteca de archivos</h3>
<p class="muted">Selecciona archivos de tu dispositivo para consultar sus metadatos,
hashes, contenido de texto, hexadecimal y representación binaria.</p>
</div>
""", unsafe_allow_html=True)

if "files" not in st.session_state:
    st.session_state.files = {}

def human_size(n):
    units = ["B", "KB", "MB", "GB", "TB"]
    value = float(n)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.2f} {unit}" if unit != "B" else f"{int(value)} B"
        value /= 1024

def add_uploads(uploaded):
    for item in uploaded or []:
        data = item.getvalue()
        digest = hashlib.sha256(data).hexdigest()
        key = hashlib.sha256((item.name + str(len(data)) + digest).encode()).hexdigest()
        st.session_state.files[key] = {
            "name": item.name, "data": data,
            "type": item.type or mimetypes.guess_type(item.name)[0] or "application/octet-stream",
            "size": len(data), "sha256": digest,
            "uploaded": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

def binary_text(data, limit):
    return " ".join(f"{byte:08b}" for byte in data[:limit])

def hex_text(data, limit):
    return " ".join(f"{byte:02X}" for byte in data[:limit])

with st.sidebar:
    st.header("Navegación")
    page = st.radio("Sección", ["My Files", "File Access", "Binary Viewer", "About"], label_visibility="collapsed")
    st.divider()
    st.caption("Privacidad")
    st.caption("Los archivos se procesan durante la sesión. No se guardan en GitHub ni en una carpeta permanente.")

if page == "File Access":
    st.header("📂 File Access")
    st.write("Pulsa el selector y elige uno o varios archivos. Tu dispositivo mostrará su propio selector.")
    uploaded = st.file_uploader("Seleccionar archivos", accept_multiple_files=True,
        help="Solo se reciben los archivos que selecciones explícitamente.")
    if uploaded:
        add_uploads(uploaded)
        st.success(f"Archivos recibidos: {len(uploaded)}")
    st.info("Puedes seleccionar imágenes, audio, documentos, ZIP y otros formatos. El contenido se recibe como bytes.")

elif page == "My Files":
    st.header("🗃️ My Files")
    files = st.session_state.files
    total = sum(f["size"] for f in files.values())
    c1, c2, c3 = st.columns(3)
    c1.metric("Archivos", len(files))
    c2.metric("Tamaño total", human_size(total))
    c3.metric("Formatos", len({Path(f["name"]).suffix.lower() for f in files.values()}))
    if not files:
        st.info("Tu biblioteca está vacía. Ve a File Access para seleccionar archivos.")
    else:
        query = st.text_input("Buscar por nombre o extensión")
        for key, f in list(files.items()):
            if query and query.lower() not in f["name"].lower():
                continue
            with st.container(border=True):
                left, mid, right = st.columns([4, 2, 2])
                left.markdown(f"**📄 {f['name']}**")
                left.caption(f"{f['type']} · {human_size(f['size'])}")
                mid.caption(f"SHA-256: `{f['sha256'][:16]}…`")
                if right.button("Abrir", key=f"open_{key}", use_container_width=True):
                    st.session_state.selected_file = key
                    st.rerun()
                st.download_button("Descargar original", data=f["data"], file_name=f["name"],
                    mime=f["type"], key=f"download_{key}", use_container_width=True)
                if st.button("Eliminar de la sesión", key=f"delete_{key}"):
                    del st.session_state.files[key]
                    if st.session_state.get("selected_file") == key:
                        st.session_state.pop("selected_file", None)
                    st.rerun()
        if st.button("Vaciar biblioteca", type="secondary"):
            st.session_state.files.clear()
            st.session_state.pop("selected_file", None)
            st.rerun()

elif page == "Binary Viewer":
    st.header("🧬 Binary Viewer")
    files = st.session_state.files
    if not files:
        st.info("Primero selecciona archivos en File Access.")
    else:
        keys = list(files)
        labels = {k: files[k]["name"] for k in keys}
        default_key = st.session_state.get("selected_file", keys[0])
        if default_key not in keys:
            default_key = keys[0]
        selected = st.selectbox("Archivo", keys, index=keys.index(default_key), format_func=lambda k: labels[k])
        f = files[selected]
        data = f["data"]
        st.subheader(f"📄 {f['name']}")
        a, b, c = st.columns(3)
        a.metric("Tamaño", human_size(len(data)))
        b.metric("Bytes", f"{len(data):,}")
        c.metric("Tipo MIME", f["type"])
        st.write("**SHA-256**")
        st.code(f["sha256"])
        view = st.radio("Vista", ["Binario", "Hexadecimal", "Texto"], horizontal=True)
        max_bytes = st.slider("Bytes que se muestran en pantalla", 16, max(16, min(len(data), 8192)),
            min(max(16, len(data)), 512), step=16)
        if view == "Binario":
            rendered, suffix = binary_text(data, max_bytes), ".bin.txt"
            st.text_area("Contenido binario (8 bits por byte)", rendered, height=260)
        elif view == "Hexadecimal":
            rendered, suffix = hex_text(data, max_bytes), ".hex.txt"
            st.text_area("Contenido hexadecimal", rendered, height=260)
        else:
            rendered, suffix = data[:max_bytes].decode("utf-8", errors="replace"), ".txt"
            st.text_area("Contenido de texto (UTF-8, vista previa)", rendered, height=260)
        if len(data) > max_bytes:
            st.caption(f"Vista previa: {max_bytes:,} de {len(data):,} bytes. El archivo original completo sigue disponible.")
        st.download_button("Descargar esta vista", data=rendered.encode("utf-8"),
            file_name=f["name"] + suffix, mime="text/plain")
        st.download_button("Descargar archivo original", data=data, file_name=f["name"], mime=f["type"])
        with st.expander("Información completa del archivo"):
            st.json({"name": f["name"], "extension": Path(f["name"]).suffix.lower(),
                "mime_type": f["type"], "size_bytes": f["size"], "size_human": human_size(f["size"]),
                "sha256": f["sha256"], "received_at": f["uploaded"]})

else:
    st.header("Acerca de JisusDev File Studio")
    st.markdown("""
- **Python + Streamlit:** interfaz y procesamiento.
- **File uploader:** recibe los archivos que eliges.
- **Binary Viewer:** representa cada byte como 8 bits.
- **SHA-256:** huella para comprobar integridad.

**Importante:** GitHub almacena el código, no los archivos que importas desde la aplicación.
Si despliegas la app en la nube, los archivos seleccionados se transmiten al servidor durante la sesión.
No importes archivos privados o sensibles en una instancia pública.
""")
