import streamlit as st
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.units import inch
from reportlab.lib.colors import HexColor
import io

def crear_pdf(nombre, edad, deporte):
    buffer = io.BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    ancho, alto = letter

    color_titulo = HexColor('#1E3A8A')
    color_subtitulo = HexColor('#3B82F6')
    color_texto = HexColor('#1F2937')

    c.setFillColor(HexColor('#EFF6FF'))
    c.rect(0, alto - 2*inch, ancho, 2*inch, fill=1, stroke=0)
    c.setFillColor(color_titulo)
    c.setFont("Helvetica-Bold", 32)
    c.drawCentredString(ancho/2, alto - 1*inch, "Presentación Personal")

    c.setStrokeColor(color_subtitulo)
    c.setLineWidth(3)
    c.line(1.5*inch, alto - 1.5*inch, ancho - 1.5*inch, alto - 1.5*inch)

    y_position = alto - 3*inch
    c.setFillColor(color_subtitulo)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(1.5*inch, y_position, "Nombre:")
    c.setFillColor(color_texto)
    c.setFont("Helvetica", 20)
    c.drawString(3*inch, y_position, nombre)

    y_position -= 0.8*inch
    c.setFillColor(color_subtitulo)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(1.5*inch, y_position, "Edad:")
    c.setFillColor(color_texto)
    c.setFont("Helvetica", 20)
    c.drawString(3*inch, y_position, f"{edad} años")

    y_position -= 0.8*inch
    c.setFillColor(color_subtitulo)
    c.setFont("Helvetica-Bold", 20)
    c.drawString(1.5*inch, y_position, "Deporte Favorito:")
    c.setFillColor(color_texto)
    c.setFont("Helvetica", 20)
    c.drawString(4.2*inch, y_position, deporte)

    y_position -= 1.5*inch
    mensaje = f"¡Hola! Mi nombre es {nombre}, tengo {edad} años y me apasiona el {deporte}."
    c.setFillColor(color_texto)
    c.setFont("Helvetica-Oblique", 14)
    max_width = ancho - 3*inch
    palabras = mensaje.split()
    lineas = []
    linea_actual = ""

    for palabra in palabras:
        test_linea = linea_actual + " " + palabra if linea_actual else palabra
        if c.stringWidth(test_linea, "Helvetica-Oblique", 14) < max_width:
            linea_actual = test_linea
        else:
            lineas.append(linea_actual)
            linea_actual = palabra
    if linea_actual:
        lineas.append(linea_actual)

    for linea in lineas:
        c.drawCentredString(ancho/2, y_position, linea)
        y_position -= 0.3*inch

    c.setFillColor(HexColor('#9CA3AF'))
    c.setFont("Helvetica", 10)
    c.drawCentredString(ancho/2, 0.5*inch, "Generado con Streamlit + ReportLab")

    c.save()
    pdf_bytes = buffer.getvalue()
    buffer.close()
    return pdf_bytes

def main():
    st.set_page_config(page_title="Generador de Presentación Personal", page_icon="📄", layout="centered")
    st.title("📄 Generador de Presentación Personal en PDF")
    st.markdown("---")
    st.markdown("Completa el siguiente formulario para generar tu presentación personal en formato PDF.")

    with st.form("formulario_personal"):
        st.subheader("📝 Información Personal")
        nombre = st.text_input("Nombre completo", placeholder="Ej: Juan Pérez")
        edad = st.slider("Edad", 1, 100, 25)
        deporte = st.selectbox("Deporte favorito", [
            "Selecciona un deporte...",
            "Fútbol", "Baloncesto", "Tenis", "Natación", "Ciclismo", "Voleibol"
        ])
        submitted = st.form_submit_button("🎯 Generar PDF")

    # Aquí se ejecuta después del formulario
    if submitted:
        if not nombre or deporte == "Selecciona un deporte...":
            st.error("Por favor completa todos los campos.")
        else:
            pdf_bytes = crear_pdf(nombre, edad, deporte)
            st.success("✅ ¡PDF generado exitosamente!")

            # Mover el botón de descarga FUERA del form
            st.download_button(
                label="📥 Descargar PDF",
                data=pdf_bytes,
                file_name=f"presentacion_{nombre.replace(' ', '_')}.pdf",
                mime="application/pdf",
                use_container_width=True
            )

            st.info("""
            **✨ Tu presentación personal está lista para descargar.**
            El PDF incluye:
            - Tu nombre completo
            - Tu edad
            - Tu deporte favorito
            - Un mensaje personalizado
            """)

    st.markdown("---")
    st.markdown("<div style='text-align:center;color:#6B7280;font-size:0.9em;'>Desarrollado con ❤️ usando Streamlit y ReportLab</div>", unsafe_allow_html=True)

if __name__ == "__main__":
    main()
