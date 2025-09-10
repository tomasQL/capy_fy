from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import Table, TableStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def create_vet_form(output_filename='ficha_individual.pdf'):
    # Crear el canvas con tamaño A4
    c = canvas.Canvas(output_filename, pagesize=A4)
    width, height = A4

    # Dibujar el logo y encabezado
    c.drawString(50, height - 50, "C.E.R.E.F.")
    c.drawString(50, height - 70, "CENTRO DE REHABILITACIÓN FAUNA")
    
    # Información principal
    c.drawString(width - 200, height - 50, "FICHA INDIVIDUAL")
    c.drawString(width - 200, height - 70, "FECHA INGRESO")

    # Reseña - Primera sección
    c.rect(45, height - 150, width - 90, 60)
    c.drawString(50, height - 120, "Nombre común:")
    c.drawString(50, height - 135, "Especie:")
    c.drawString(50, height - 150, "Sexo:")
    
    c.drawString(width/2, height - 120, "Edad:")
    c.drawString(width/2, height - 135, "Peso:")
    c.drawString(width/2, height - 150, "Marcas/ID (chip):")

    # Anamnesis - Segunda sección
    c.rect(45, height - 250, width - 90, 80)
    c.drawString(50, height - 180, "Donante:")
    c.drawString(50, height - 195, "Fono:")
    c.drawString(50, height - 210, "Dirección:")
    c.drawString(50, height - 225, "Obtención del animal:")

    # Examen clínico
    c.rect(45, height - 450, width - 90, 180)
    c.drawString(50, height - 280, "Examen clínico")
    c.drawString(50, height - 300, "Inspección general")

    # Crear checkboxes para apariencia
    def create_checkbox(x, y, text):
        c.rect(x, y, 10, 10)
        c.drawString(x + 15, y, text)

    # Apariencia
    c.drawString(50, height - 330, "Apariencia:")
    create_checkbox(50, height - 350, "Saludable")
    create_checkbox(50, height - 365, "Descuidado")
    create_checkbox(50, height - 380, "Sucio")

    # Comportamiento
    c.drawString(180, height - 330, "Comportamiento:")
    create_checkbox(180, height - 350, "Depresivo")
    create_checkbox(180, height - 365, "Tranquilo")
    create_checkbox(180, height - 380, "Alerta")
    create_checkbox(180, height - 395, "Agresivo")

    # Sistemas afectados
    c.rect(45, height - 600, width - 90, 130)
    c.drawString(50, height - 480, "Sistema(s) afectado(s):")
    sistemas = ["Visual", "Auditivo", "Digestivo", "Respiratorio", 
               "Locomotor", "Tegumentario", "Nervioso"]
    y = height - 500
    for sistema in sistemas:
        create_checkbox(50, y, sistema)
        y -= 15

    # Diagnóstico y plan de tratamiento
    c.rect(45, height - 700, width - 90, 80)
    c.drawString(50, height - 640, "Diagnóstico:")
    c.drawString(50, height - 670, "Plan de Tratamiento:")

    # Información del veterinario
    c.line(50, height - 750, width/2 - 50, height - 750)
    c.line(width/2 + 50, height - 750, width - 50, height - 750)
    c.drawString(70, height - 765, "Voluntario")
    c.drawString(width/2 + 70, height - 765, "Médico Veterinario")

    # Guardar el PDF
    c.save()

if __name__ == "__main__":
    create_vet_form()