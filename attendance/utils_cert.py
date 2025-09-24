from PIL import Image, ImageDraw
from io import BytesIO
from django.http import HttpResponse
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def render_certificate_to_pdf(name_text, affiliation_text, day_label, template_file="format1.png"):

    # กำหนด path ของ template
    template_path = os.path.join(
        BASE_DIR, "attendance", "static", "attendance", "assets", "images", template_file
    )

    # ตรวจสอบว่าไฟล์ template มีอยู่จริง
    if not os.path.exists(template_path):
        raise FileNotFoundError(f"ไม่พบไฟล์ template: {template_path}")

    # โหลด template
    img = Image.open(template_path).convert("RGB")
    draw = ImageDraw.Draw(img)

    # ขนาดตัวอักษร
    name_font_size = 48
    aff_font_size = 28
    day_font_size = 24

    # ขนาดรูป
    w, h = img.size
    name_x = w // 2
    name_y = int(h * 0.45)
    aff_x = w // 2
    aff_y = name_y + 70
    day_x = w - 300
    day_y = h - 120

    # ฟังก์ชันวาดข้อความตรงกลาง ใช้ textbbox()
    def draw_centered_text(text, x, y):
        bbox = draw.textbbox((0, 0), text)
        text_w = bbox[2] - bbox[0]
        text_h = bbox[3] - bbox[1]
        draw.text((x - text_w / 2, y - text_h / 2), text, fill=(0, 0, 0))

    draw_centered_text(name_text, name_x, name_y)
    draw_centered_text(affiliation_text, aff_x, aff_y)
    draw_centered_text(day_label, day_x, day_y)

    # แปลงเป็น PDF
    pdf_bytes = BytesIO()
    img.save(pdf_bytes, format="PDF")
    pdf_bytes.seek(0)
    return pdf_bytes
