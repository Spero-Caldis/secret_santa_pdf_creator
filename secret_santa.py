import io
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import LETTER
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import pikepdf
import random
import os

def create_locked_pdf(filename, text, password):
    """
    Creates a PDF file with the given text (large & centered), protected with the provided password.

    :param filename: Output PDF file name (e.g., 'output.pdf')
    :param text: The word or text to write in the PDF
    :param password: The password to lock the PDF
    """
    # Page size
    width, height = LETTER
    font_size = 48

    # Create a PDF in memory
    packet = io.BytesIO()
    can = canvas.Canvas(packet, pagesize=LETTER)

    # Optionally use a custom font. This uses Helvetica (built-in).
    can.setFont("Helvetica-Bold", font_size)

    # Calculate text width and height for centering
    text_width = can.stringWidth(text, "Helvetica-Bold", font_size)
    x = (width - text_width) / 2
    y = (height - font_size) / 2  # Centered vertically

    # Draw the text
    can.drawString(x, y, text)
    can.save()

    # Save the PDF in memory
    packet.seek(0)

    # Write to a temporary unlocked PDF
    temp_pdf = "temp_unlocked.pdf"
    with open(temp_pdf, "wb") as f:
        f.write(packet.getvalue())

    # Use pikepdf to lock the PDF with a password
    pdf = pikepdf.open(temp_pdf)
    pdf.save(
        filename,
        encryption=pikepdf.Encryption(owner=password, user=password, R=4)
    )
    pdf.close()

    # Clean up temp file
    os.remove(temp_pdf)

def draw_names(names):
    temp = names
    random.shuffle(temp)
    for i in range(0, len(temp)):
        santa = temp[i]
        child = temp[(i + 1)%(len(temp))]
        print(f"santa = {santa}, child = {child}")
        create_locked_pdf(santa+".pdf", child, santa)

names = ["bob", "sam", "sally", "john"]

draw_names(names)