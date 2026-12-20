import streamlit as st
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import io
import os
import urllib.request
import cv2
import numpy as np

CODE_DAY = st.secrets.get("CODE_DAY", "WB8492X")
CODE_MONTH = st.secrets.get("CODE_MONTH", "OZON7741K")
PAY_LINK_DAY = st.secrets.get("PAY_LINK_DAY", "https://boosty.to")
PAY_LINK_MONTH = st.secrets.get("PAY_LINK_MONTH", "https://boosty.to")

st.set_page_config(page_title="CardAI Studio PRO", page_icon="✨", layout="wide")

st.markdown("""
<style>
@keyframes fadeSlideUp {
  0% { opacity: 0; transform: translateY(22px) scale(0.98); }
  100% { opacity: 1; transform: translateY(0) scale(1); }
}
@keyframes shimmerFlow {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
@keyframes pulseGlow {
  0%, 100% { box-shadow: 0 0 20px rgba(124, 58, 237, 0.25); }
  50% { box-shadow: 0 0 38px rgba(236, 72, 153, 0.45); }
}
.main .block-container { animation: fadeSlideUp 0.65s ease-out; padding-top: 1.4rem; max-width: 1200px; }
.hero-box {
  background: linear-gradient(135deg, rgba(124, 58, 237, 0.16), rgba(236, 72, 153, 0.12), rgba(59, 130, 246, 0.14));
  background-size: 200% 200%;
  animation: shimmerFlow 8s ease infinite, fadeSlideUp 0.6s ease-out;
  border: 1px solid rgba(124, 58, 237, 0.3);
  border-radius: 24px; padding: 26px 32px; margin-bottom: 20px;
}
.hero-title {
  font-size: 2.35rem; font-weight: 900;
  background: linear-gradient(90deg, #A78BFA, #F472B6, #60A5FA, #A78BFA);
  background-size: 250% auto;
  -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  animation: shimmerFlow 4.5s linear infinite; margin-bottom: 6px;
}
.hero-subtitle { font-size: 1.05rem; opacity: 0.88; font-weight: 500; }
[data-testid="stFileUploader"] {
  background: linear-gradient(145deg, rgba(124, 58, 237, 0.06), rgba(59, 130, 246, 0.06));
  border: 2px dashed rgba(124, 58, 237, 0.5); border-radius: 22px; padding: 22px;
  transition: all 0.35s ease;
}
[data-testid="stFileUploader"]:hover { border-color: #EC4899; transform: translateY(-3px); }
.stButton > button, .stDownloadButton > button {
  background: linear-gradient(90deg, #7C3AED, #EC4899); color: white; border: none;
  border-radius: 16px; padding: 0.8rem 1.8rem; font-size: 1.05rem; font-weight: 800;
  transition: all 0.3s ease; animation: pulseGlow 3.5s infinite;
}
.stButton > button:hover, .stDownloadButton > button:hover {
  transform: translateY(-3px) scale(1.02); box-shadow: 0 12px 28px rgba(236, 72, 153, 0.5); color: white;
}
[data-testid="stImage"] img {
  border-radius: 20px; box-shadow: 0 16px 40px rgba(0,0,0,0.22);
  animation: fadeSlideUp 0.7s ease-out; transition: transform 0.35s ease;
}
[data-testid="stImage"] img:hover { transform: scale(1.015); }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero-box">
  <div class="hero-title">✨ CardAI Studio PRO</div>
  <div class="hero-subtitle">Студийная инфографика для Wildberries и Ozon за 5 секунд • Удаление фона + 4 стиля</div>
</div>
""", unsafe_allow_html=True)
with st.container(border=True):
    col_t1, col_t2, col_t3 = st.columns([1.15, 1.15, 1.7])
    with col_t1:
        st.link_button("⚡ Доступ 1 день — 99 ₽", PAY_LINK_DAY, use_container_width=True)
    with col_t2:
        st.link_button("👑 Безлимит месяц — 299 ₽", PAY_LINK_MONTH, use_container_width=True)
    with col_t3:
        user_code = st.text_input("Код:", type="password", placeholder="🔑 Введите код после оплаты", label_visibility="collapsed")

clean_code = user_code.strip().upper()
is_pro = clean_code in [CODE_DAY, CODE_MONTH]

if clean_code == CODE_DAY:
    st.success("✅ **Тариф «1 день» активирован!** Водяной знак отключён.")
elif clean_code == CODE_MONTH:
    st.success("👑 **Тариф «Месяц PRO» активирован!** Водяной знак отключён.")
else:
    st.info("💡 **Бесплатный предпросмотр:** настройте стиль и загрузите фото — карточку можно оценить до оплаты.")

with st.expander("🎨 Дизайн-студия: стиль шаблона, плашки преимуществ и цвета", expanded=True):
    c_set1, c_set2, c_set3 = st.columns([1.2, 1.2, 1])
    with c_set1:
        template_style = st.selectbox("Стиль оформления", [
            "💎 Премиум Градиент (светлый + плашки справа)",
            "🔥 Маркетплейс ХИТ (яркий акцент + капсулы)",
            "🌿 Эко / Минимализм (мягкий зелёный градиент)",
            "⚡ Кибер / Техно (тёмный неон + контраст)"
        ])
        title_text = st.text_input("Главный заголовок", "ИГРОВАЯ МЫШЬ PRO")
        subtitle_text = st.text_input("Подзаголовок", "Беспроводная • 26 000 DPI")
    with c_set2:
        badge_text = st.text_input("Верхний стикер", "ХИТ ПРОДАЖ")
        feature_1 = st.text_input("Преимущество 1", "Сенсор 26K DPI")
        feature_2 = st.text_input("Преимущество 2", "Вес всего 58 г")
    with c_set3:
        feature_3 = st.text_input("Преимущество 3", "Заряд до 90 ч")
        bg_color = st.color_picker("Цвет фона", "#EEF2FF")
        accent_color = st.color_picker("Цвет плашек", "#7C3AED")

uploaded_file = st.file_uploader("📸 Шаг 1: Загрузите фото товара (JPG, PNG, WEBP)", type=["jpg", "jpeg", "png", "webp"])
@st.cache_resource
def get_fonts():
    font_dir = os.path.expanduser("~/.cardai_fonts")
    os.makedirs(font_dir, exist_ok=True)
    f_path = os.path.join(font_dir, "Montserrat.ttf")
    try:
        if not os.path.exists(f_path):
            f_url = "".join(["https://", "github.com", "/google/fonts/raw/main/ofl/montserrat/Montserrat%5Bwght%5D.ttf"])
            urllib.request.urlretrieve(f_url, f_path)
        return (
            ImageFont.truetype(f_path, 58),
            ImageFont.truetype(f_path, 28),
            ImageFont.truetype(f_path, 28),
            ImageFont.truetype(f_path, 31)
        )
    except Exception:
        for sys_f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "arialbd.ttf"]:
            if os.path.exists(sys_f):
                return (
                    ImageFont.truetype(sys_f, 52),
                    ImageFont.truetype(sys_f, 26),
                    ImageFont.truetype(sys_f, 26),
                    ImageFont.truetype(sys_f, 29)
                )
        d = ImageFont.load_default()
        return d, d, d, d

@st.cache_resource
def load_u2net_model():
    model_dir = os.path.expanduser("~/.u2net")
    os.makedirs(model_dir, exist_ok=True)
    model_path = os.path.join(model_dir, "u2net.onnx")
    if not os.path.exists(model_path):
        m_url = "".join(["https://", "huggingface.co", "/tomjackson2023/rembg/resolve/main/u2net.onnx"])
        urllib.request.urlretrieve(m_url, model_path)
    return cv2.dnn.readNetFromONNX(model_path)

def remove_bg_pro(pil_img):
    net = load_u2net_model()
    img = np.array(pil_img.convert("RGB"))
    blob = cv2.dnn.blobFromImage(img, 1/255.0, (320, 320), (0.485*255, 0.456*255, 0.406*255), swapRB=False)
    net.setInput(blob)
    mask = net.forward()[0][0]
    mask = (mask - mask.min()) / (mask.max() - mask.min() + 1e-8)
    mask = cv2.resize(mask, (img.shape[1], img.shape[0]), interpolation=cv2.INTER_CUBIC)
    mask_u8 = cv2.GaussianBlur((mask * 255).astype(np.uint8), (5, 5), 0)
    _, mask_clean = cv2.threshold(mask_u8, 115, 255, cv2.THRESH_TOZERO)
    return Image.fromarray(np.dstack((img, mask_clean)))
def hex_to_rgb(hex_str):
    h = hex_str.lstrip('#')
    return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))

def create_gradient_bg(width, height, c1, c2, dark_mode=False):
    base = Image.new("RGBA", (width, height), c1)
    draw = ImageDraw.Draw(base)
    for y in range(height):
        ratio = y / height
        r = int(c1[0] * (1 - ratio) + c2[0] * ratio)
        g = int(c1[1] * (1 - ratio) + c2[1] * ratio)
        b = int(c1[2] * (1 - ratio) + c2[2] * ratio)
        draw.line([(0, y), (width, y)], fill=(r, g, b, 255))
    glow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    g_draw = ImageDraw.Draw(glow)
    spot = (255, 255, 255, 110) if not dark_mode else (*c2, 95)
    g_draw.ellipse([(-120, 120), (680, 920)], fill=spot)
    g_draw.ellipse([(350, 450), (1050, 1150)], fill=(255, 255, 255, 70) if not dark_mode else (*c1, 80))
    glow = glow.filter(ImageFilter.GaussianBlur(65))
    return Image.alpha_composite(base, glow)

def add_watermark(card_img):
    watermark = Image.new("RGBA", card_img.size, (0, 0, 0, 0))
    txt_layer = Image.new("RGBA", (1500, 1500), (0, 0, 0, 0))
    draw = ImageDraw.Draw(txt_layer)
    _, font_wm, _, _ = get_fonts()
    for y in range(80, 1400, 210):
        for x in range(40, 1400, 460):
            draw.text((x, y), "ДЕМО • CARDAI", fill=(20, 25, 45, 65), font=font_wm)
    rotated = txt_layer.rotate(28, expand=False)
    watermark.paste(rotated, ((card_img.width - rotated.width)//2, (card_img.height - rotated.height)//2))
    return Image.alpha_composite(card_img.convert("RGBA"), watermark).convert("RGB")
def create_card(input_image):
    no_bg = remove_bg_pro(input_image)
    width, height = 900, 1200
    bg_rgb = hex_to_rgb(bg_color)
    acc_rgb = hex_to_rgb(accent_color)

    is_dark = "Кибер" in template_style
    if is_dark:
        card = create_gradient_bg(width, height, (15, 23, 42), (30, 27, 75), dark_mode=True)
        text_main, pill_bg, pill_text = "#FFFFFF", (30, 41, 59, 230), "#F8FAFC"
    elif "Эко" in template_style:
        card = create_gradient_bg(width, height, (240, 253, 244), (220, 252, 231))
        text_main, pill_bg, pill_text = "#064E3B", (255, 255, 255, 235), "#065F46"
    else:
        lighter = tuple(min(255, c + 30) for c in bg_rgb)
        card = create_gradient_bg(width, height, (255, 255, 255), lighter)
        text_main, pill_bg, pill_text = "#0F172A", (255, 255, 255, 240), "#1E293B"

    draw = ImageDraw.Draw(card)
    font_title, font_badge, font_sub, font_feat = get_fonts()

    if badge_text:
        draw.rounded_rectangle([(50, 45), (430, 105)], radius=28, fill=(*acc_rgb, 255))
        draw.text((78, 59), badge_text.upper()[:22], fill="white", font=font_badge)
    if title_text:
        draw.text((50, 125), title_text.upper()[:25], fill=text_main, font=font_title)
    if subtitle_text:
        draw.text((52, 198), subtitle_text[:38], fill=(*acc_rgb, 255) if not is_dark else "#A78BFA", font=font_sub)

    no_bg.thumbnail((620, 680), Image.Resampling.LANCZOS)
    img_w, img_h = no_bg.size
    pos_x, pos_y = 45, 285 + (680 - img_h) // 2

    shadow = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).ellipse([(pos_x + 50, pos_y + img_h - 30), (pos_x + img_w - 50, pos_y + img_h + 35)], fill=(15, 23, 42, 95))
    card = Image.alpha_composite(card, shadow.filter(ImageFilter.GaussianBlur(22)))

    aura = Image.new("RGBA", (width, height), (0, 0, 0, 0))
    ImageDraw.Draw(aura).ellipse([(pos_x + 40, pos_y + 40), (pos_x + img_w - 40, pos_y + img_h - 40)], fill=(*acc_rgb, 65))
    card = Image.alpha_composite(card, aura.filter(ImageFilter.GaussianBlur(45)))

    card.paste(no_bg, (pos_x, pos_y), no_bg)
    draw = ImageDraw.Draw(card)

    feats = [f for f in [feature_1, feature_2, feature_3] if f.strip()]
    pill_y = 330
    for idx, feat in enumerate(feats):
        bx1, by1, bx2, by2 = 520, pill_y, 855, pill_y + 125
        draw.rounded_rectangle([(bx1 + 4, by1 + 8), (bx2 + 4, by2 + 8)], radius=24, fill=(15, 23, 42, 35))
        draw.rounded_rectangle([(bx1, by1), (bx2, by2)], radius=24, fill=pill_bg, outline=(*acc_rgb, 150), width=2)
        draw.ellipse([(bx1 + 18, by1 + 44), (bx1 + 54, by1 + 80)], fill=(*acc_rgb, 255))
        draw.text((bx1 + 30, by1 + 45), str(idx + 1), fill="white", font=font_badge)
        words = feat.strip().split()
        if len(feat) > 15 and len(words) > 1:
            mid = len(words) // 2
            draw.text((bx1 + 68, by1 + 28), " ".join(words[:mid])[:18], fill=pill_text, font=font_feat)
            draw.text((bx1 + 68, by1 + 66), " ".join(words[mid:])[:18], fill=pill_text, font=font_feat)
        else:
            draw.text((bx1 + 68, by1 + 45), feat[:18], fill=pill_text, font=font_feat)
        pill_y += 155

    draw.rounded_rectangle([(50, 1065), (850, 1145)], radius=22, fill=(*acc_rgb, 255))
    draw.text((85, 1088), "★ ОРИГИНАЛЬНОЕ КАЧЕСТВО • БЫСТРАЯ ДОСТАВКА", fill="white", font=font_badge)
    return card.convert("RGB")

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    if st.button("✨ Сгенерировать дорогую карточку", use_container_width=True):
        with st.spinner("🎨 Нейросеть вырезает фон, строит тени и собирает дизайн..."):
            st.session_state["clean_card"] = create_card(image)

    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.markdown("### 📷 Исходное фото")
        st.image(image, use_container_width=True)
    with col2:
        st.markdown("### ✨ Готовая карточка WB / Ozon")
        if "clean_card" in st.session_state:
            final_img = st.session_state["clean_card"] if is_pro else add_watermark(st.session_state["clean_card"])
            st.image(final_img, use_container_width=True)
            buf = io.BytesIO()
            final_img.save(buf, format="PNG", quality=100)
            btn_label = "⬇️ Скачать карточку в HD (без знака)" if is_pro else "⬇️ Скачать демо-версию"
            st.download_button(btn_label, data=buf.getvalue(), file_name="cardai_pro.png", mime="image/png", use_container_width=True)
