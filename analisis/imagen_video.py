"""Imagen con botón de reproducir que enlaza al vídeo. Uso: python3 analisis/imagen_video.py .   (escribe docs/img/video_es.jpg y video_en.jpg)"""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(sys.argv[1]) / "docs/img"; bk = lambda n: ImageFont.truetype("/System/Library/Fonts/Supplemental/Baskerville.ttc", n)
W, H = 1280, 480; S = 3
for f, t, s in (("video_es.jpg", "Cómo se lee una carta en clave", "Vídeo de un minuto, con subtítulos"), ("video_en.jpg", "How a letter in cipher is read", "One-minute video in Spanish, with Spanish subtitles")):
    i = Image.open(D / "1687_londres.jpg").convert("RGB"); i = i.crop((160, 410, 1360, 700)).resize((W, 309), Image.LANCZOS); b = Image.new("RGB", (W, H), (42, 30, 23)); b.paste(Image.blend(i, Image.new("RGB", i.size, (42, 30, 23)), .25), (0, 0))
    c = Image.new("L", (200 * S, 200 * S)); d = ImageDraw.Draw(c); d.ellipse((10 * S, 10 * S, 190 * S, 190 * S), fill=235); d.polygon([(78 * S, 58 * S), (78 * S, 142 * S), (148 * S, 100 * S)], fill=0)
    b.paste((150, 32, 32), (540, 54), c.resize((200, 200), Image.LANCZOS)); tri = Image.new("L", c.size); ImageDraw.Draw(tri).polygon([(78 * S, 58 * S), (78 * S, 142 * S), (148 * S, 100 * S)], fill=255); b.paste((255, 255, 255), (540, 54), tri.resize((200, 200), Image.LANCZOS))
    d = ImageDraw.Draw(b); d.text((W / 2, 395), t, font=bk(62), fill=(244, 234, 214), anchor="ms"); d.text((W / 2, 445), s, font=bk(32), fill=(201, 165, 92), anchor="ms"); b.save(D / f, quality=90)
