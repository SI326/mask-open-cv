import cv2
import numpy as np

# Load Haar Cascade
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")

# Load mask (PNG with alpha)
mask = cv2.imread("ChatGPT Image Nov 29, 2025, 04_37_09 PM.png", cv2.IMREAD_UNCHANGED)

# Check mask loading
if mask is None:
    print("❌ mask.png NOT FOUND! Place it in the same folder as this script.")
    exit()
else:
    print("✅ mask loaded:", mask.shape)

cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

def overlay_mask(frame, x, y, w, h, mask):
    mask_resized = cv2.resize(mask, (w, h))
    mask_rgb = mask_resized[:, :, :3]
    mask_alpha = mask_resized[:, :, 3] / 255.0

    roi = frame[y:y+h, x:x+w]

    for c in range(3):
        roi[:, :, c] = roi[:, :, c] * (1 - mask_alpha) + mask_rgb[:, :, c] * mask_alpha

    frame[y:y+h, x:x+w] = roi
    return frame

print("Press 'q' to quit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.2, 6)

    for (x, y, w, h) in faces:
        frame = overlay_mask(frame, x, y, w, h, mask)

    cv2.imshow("Mask Overlay", frame)

    if cv2.waitKey(1) & 0xFF == 'q' :
        break

cap.release()
cv2.destroyAllWindows()
