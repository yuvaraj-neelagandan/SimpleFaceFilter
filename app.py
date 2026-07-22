import cv2
import mediapipe as mp
import numpy as np
import streamlit as st

# ---------------------------------
# PAGE
# ---------------------------------

st.set_page_config(
    page_title="AI Face Filter",
    page_icon="🐾",
    layout="centered"
)

st.markdown("""
<style>
.stApp{
    background:#111111;
    color:white;
}
h1{
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

st.title("AI Face Filter")
st.caption("Real-time Dog & Cat Face Filter")

filter_type = st.radio(
    "Choose Filter",
    ["Dog", "Cat"],
    horizontal=True
)

start_camera = st.toggle("Start Camera")

# ---------------------------------
# LOAD ASSETS
# ---------------------------------

DOG_EARS = cv2.imread(
    "assets/dog/ears.png",
    cv2.IMREAD_UNCHANGED
)

DOG_NOSE = cv2.imread(
    "assets/dog/nose.png",
    cv2.IMREAD_UNCHANGED
)

CAT_EARS = cv2.imread(
    "assets/cat/ears.png",
    cv2.IMREAD_UNCHANGED
)

CAT_NOSE = cv2.imread(
    "assets/cat/nose.png",
    cv2.IMREAD_UNCHANGED
)

# ---------------------------------
# OVERLAY PNG
# ---------------------------------

def overlay_png(background, overlay, x, y, width):

    if overlay is None:
        return background

    h, w = overlay.shape[:2]

    scale = width / w

    overlay = cv2.resize(
        overlay,
        (
            int(w * scale),
            int(h * scale)
        )
    )

    h, w = overlay.shape[:2]

    if x < 0:
        overlay = overlay[:, -x:]
        w = overlay.shape[1]
        x = 0

    if y < 0:
        overlay = overlay[-y:, :]
        h = overlay.shape[0]
        y = 0

    if x + w > background.shape[1]:
        overlay = overlay[:, :background.shape[1] - x]
        w = overlay.shape[1]

    if y + h > background.shape[0]:
        overlay = overlay[:background.shape[0] - y, :]
        h = overlay.shape[0]

    if h <= 0 or w <= 0:
        return background

    if overlay.shape[2] == 4:

        alpha = overlay[:, :, 3] / 255.0

        for c in range(3):

            background[y:y+h, x:x+w, c] = (
                alpha * overlay[:, :, c]
                + (1 - alpha)
                * background[y:y+h, x:x+w, c]
            )

    return background

# ---------------------------------
# FILTER
# ---------------------------------

def apply_filter(frame, face_landmarks, filter_name):

    h, w, _ = frame.shape

    forehead = face_landmarks.landmark[10]
    nose = face_landmarks.landmark[1]

    left_face = face_landmarks.landmark[234]
    right_face = face_landmarks.landmark[454]

    forehead_x = int(forehead.x * w)
    forehead_y = int(forehead.y * h)

    nose_x = int(nose.x * w)
    nose_y = int(nose.y * h)

    face_width = int(
        abs(right_face.x - left_face.x) * w
    )

    if filter_name == "Dog":
        ears = DOG_EARS
        nose_img = DOG_NOSE
    else:
        ears = CAT_EARS
        nose_img = CAT_NOSE

    if ears is None or nose_img is None:
        return frame

    # EARS

    ear_width = int(face_width * 1.5)

    frame = overlay_png(
        frame,
        ears,
        forehead_x - ear_width // 2,
        forehead_y - int(face_width * 0.85),
        ear_width
    )

    # NOSE

    nose_width = int(face_width * 0.35)

    frame = overlay_png(
        frame,
        nose_img,
        nose_x - nose_width // 2,
        nose_y - nose_width // 3,
        nose_width
    )

    return frame

# ---------------------------------
# MEDIAPIPE
# ---------------------------------

mp_face_mesh = mp.solutions.face_mesh

face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

frame_placeholder = st.empty()

# ---------------------------------
# CAMERA
# ---------------------------------

if start_camera:

    cap = cv2.VideoCapture(0)

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

    if not cap.isOpened():
        st.error("Cannot access camera")
        st.stop()

    while True:

        success, frame = cap.read()

        if not success:
            break

        frame = cv2.flip(frame, 1)

        rgb = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2RGB
        )

        results = face_mesh.process(rgb)

        if results.multi_face_landmarks:

            for landmarks in results.multi_face_landmarks:

                rgb = apply_filter(
                    rgb,
                    landmarks,
                    filter_type
                )

        frame_placeholder.image(
            rgb,
            channels="RGB",
            use_container_width=True
        )

    cap.release()

else:
    st.info("Turn on the camera to start")

st.caption("Built with Streamlit • OpenCV • MediaPipe")