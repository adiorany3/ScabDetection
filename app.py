import streamlit as st
import numpy as np
from PIL import Image
import cv2


def resize_image(image_bgr, max_size=800):
    """Resize gambar agar pemrosesan lebih ringan."""
    h, w = image_bgr.shape[:2]

    if max(h, w) <= max_size:
        return image_bgr

    scale = max_size / max(h, w)
    new_w = int(w * scale)
    new_h = int(h * scale)

    return cv2.resize(
        image_bgr,
        (new_w, new_h),
        interpolation=cv2.INTER_AREA
    )


def calculate_confidence(
    affected_percentage,
    area_threshold,
    is_scab
):
    """Hitung confidence sederhana berbasis area terdampak."""
    if is_scab:
        confidence = 60 + (affected_percentage - area_threshold) * 3
        return int(min(95, max(60, confidence)))

    confidence = 95 - affected_percentage * 6
    return int(min(95, max(60, confidence)))


def detect_potato_scab(
    image_array,
    min_lesion_area=150,
    area_threshold=3.0,
    sensitivity=1.0
):
    """
    Deteksi scab pada umbi kentang menggunakan segmentasi warna HSV
    dan analisis kontur.
    """
    image_bgr = cv2.cvtColor(
        image_array,
        cv2.COLOR_RGB2BGR
    )

    image_bgr = resize_image(image_bgr)

    hsv = cv2.cvtColor(
        image_bgr,
        cv2.COLOR_BGR2HSV
    )

    lower_brown = np.array(
        [
            8,
            max(20, int(45 * sensitivity)),
            max(20, int(25 * sensitivity))
        ],
        dtype=np.uint8
    )

    upper_brown = np.array(
        [
            35,
            255,
            min(255, int(180 * sensitivity))
        ],
        dtype=np.uint8
    )

    mask = cv2.inRange(
        hsv,
        lower_brown,
        upper_brown
    )

    kernel = cv2.getStructuringElement(
        cv2.MORPH_ELLIPSE,
        (7, 7)
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_OPEN,
        kernel,
        iterations=1
    )

    mask = cv2.morphologyEx(
        mask,
        cv2.MORPH_CLOSE,
        kernel,
        iterations=2
    )

    contours, _ = cv2.findContours(
        mask,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    valid_contours = []
    total_lesion_area = 0

    for contour in contours:
        area = cv2.contourArea(contour)

        if area >= min_lesion_area:
            valid_contours.append(contour)
            total_lesion_area += area

    total_pixels = image_bgr.shape[0] * image_bgr.shape[1]
    affected_percentage = total_lesion_area / total_pixels * 100

    is_scab = affected_percentage >= area_threshold

    annotated_image = image_bgr.copy()

    cv2.drawContours(
        annotated_image,
        valid_contours,
        -1,
        (0, 0, 255),
        3
    )

    status_text = (
        f"SCAB DETECTED - {affected_percentage:.2f}%"
        if is_scab
        else f"LOOKS HEALTHY - {affected_percentage:.2f}%"
    )

    text_color = (
        (0, 0, 255)
        if is_scab
        else (0, 180, 0)
    )

    cv2.putText(
        annotated_image,
        status_text,
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.9,
        text_color,
        2,
        cv2.LINE_AA
    )

    if affected_percentage > 10:
        severity = "Parah"
    elif affected_percentage > 3:
        severity = "Sedang"
    elif affected_percentage > 0.5:
        severity = "Ringan"
    else:
        severity = "Tidak ada"

    confidence = calculate_confidence(
        affected_percentage,
        area_threshold,
        is_scab
    )

    return {
        "status": "TERDETEKSI SCAB" if is_scab else "SEHAT",
        "confidence": confidence,
        "affected_pct": round(affected_percentage, 2),
        "severity": severity,
        "num_lesions": len(valid_contours),
        "annotated_image": cv2.cvtColor(
            annotated_image,
            cv2.COLOR_BGR2RGB
        ),
        "mask": mask
    }


st.set_page_config(
    page_title="Pendeteksi Scab Kentang",
    page_icon="🥔",
    layout="wide"
)

st.title("🥔 Pendeteksi Penyakit Scab pada Umbi Kentang")

st.markdown(
    """
    Prototype deteksi otomatis berbasis **computer vision**.
    Upload foto close-up umbi kentang, lalu sistem akan menandai area mencurigakan.
    """
)

with st.expander("ℹ️ Cara Kerja Sistem"):
    st.markdown(
        """
        Sistem menggunakan:

        - Segmentasi warna HSV
        - Morphological filtering
        - Analisis kontur
        - Persentase area terdampak

        Catatan: ini masih prototype berbasis aturan, bukan model deep learning.
        """
    )

st.sidebar.header("⚙️ Parameter Deteksi")

min_area = st.sidebar.slider(
    "Minimal luas lesi",
    50,
    500,
    150,
    10
)

area_threshold = st.sidebar.slider(
    "Ambang area terdampak (%)",
    0.5,
    15.0,
    3.0,
    0.5
)

sensitivity = st.sidebar.slider(
    "Sensitivitas warna",
    0.7,
    1.5,
    1.0,
    0.1
)

uploaded_file = st.file_uploader(
    "📤 Upload foto umbi kentang",
    type=[
        "jpg",
        "jpeg",
        "png"
    ]
)

if uploaded_file is not None:
    pil_image = Image.open(uploaded_file).convert("RGB")
    image_array = np.array(pil_image)

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Gambar Asli")
        st.image(
            pil_image,
            use_container_width=True
        )

    analyze = st.button(
        "🔍 Analisis Sekarang",
        type="primary",
        use_container_width=True
    )

    if analyze:
        with st.spinner("Menganalisis gambar..."):
            result = detect_potato_scab(
                image_array=image_array,
                min_lesion_area=min_area,
                area_threshold=area_threshold,
                sensitivity=sensitivity
            )

        with col2:
            st.subheader("Hasil Deteksi")
            st.image(
                result["annotated_image"],
                use_container_width=True
            )

        st.markdown("### 📊 Ringkasan Hasil")

        m1, m2, m3, m4 = st.columns(4)

        m1.metric(
            "Status",
            result["status"]
        )

        m2.metric(
            "Kepercayaan",
            f"{result['confidence']}%"
        )

        m3.metric(
            "Area Terdampak",
            f"{result['affected_pct']}%"
        )

        m4.metric(
            "Jumlah Lesi",
            result["num_lesions"]
        )

        if result["status"] == "TERDETEKSI SCAB":
            st.error(
                f"⚠️ Terdeteksi scab. Keparahan: {result['severity']}"
            )

            st.markdown(
                """
                **Rekomendasi tindakan:**

                - Pisahkan umbi dari stok sehat
                - Cek kondisi penyimpanan
                - Hindari mencampur dengan umbi siap jual
                - Gunakan hasil ini sebagai screening awal
                """
            )
        else:
            st.success(
                f"✅ Tidak terdeteksi scab signifikan. Keparahan: {result['severity']}"
            )

        with st.expander("Lihat mask deteksi"):
            st.image(
                result["mask"],
                caption="Mask area warna coklat terdeteksi",
                use_container_width=True
            )

else:
    st.info("Upload foto umbi kentang untuk mulai analisis.")

st.markdown("---")
st.caption("Prototype v1.1 | Optimized Streamlit + OpenCV")
