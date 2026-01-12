🎭 Real-Time Face Mask Overlay using OpenCV (Python)

This project uses OpenCV Haar Cascade to detect faces from a webcam and overlays a PNG mask image (with transparency) on detected faces in real time.

📌 Features

Real-time face detection using Haar Cascade

Supports PNG mask with alpha channel

Automatic resizing of mask to fit the face

Works with webcam

🧰 Requirements

Make sure the following are installed:

1️⃣ Python Version

Python 3.7 or above

Check version:

python --version

2️⃣ Required Libraries

Install dependencies using pip:

pip install opencv-python numpy

📂 Project Folder Structure

Place all files in the same directory:

face-mask-overlay/
│
├── mask_overlay.py        # Your Python script
├── mask.png               # PNG image with transparent background
└── README.md              # (Optional) Documentation


⚠️ Important

The mask image must be PNG

It must contain an alpha channel (transparent background)

🖼 Mask Image Guidelines

Use a front-facing mask image

Transparent background required

Example dimensions don’t matter (it auto-resizes)

Correct:

RGBA → 4 channels (PNG)


Incorrect:

JPG / No transparency ❌

▶️ How to Run the Code
Step 1: Open Terminal / Command Prompt

Navigate to your project folder:

cd path/to/face-mask-overlay

Step 2: Run the Script
python mask_overlay.py

Step 3: Webcam Opens

Your webcam will turn ON

Mask will appear on detected faces

❌ Exit the Program

Press:

q

⚙️ How the Code Works (Tool Explanation)
🔹 Haar Cascade
face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)


Detects faces using a pre-trained OpenCV model.

🔹 Mask Loading with Transparency
mask = cv2.imread("mask.png", cv2.IMREAD_UNCHANGED)


Loads PNG image including alpha channel.

🔹 Face Detection
faces = face_cascade.detectMultiScale(gray, 1.2, 6)


Detects faces and returns (x, y, w, h) bounding boxes.

🔹 Mask Overlay Logic

Resize mask to face size

Extract RGB and alpha channel

Blend mask with face region using alpha transparency

roi[:, :, c] = roi[:, :, c] * (1 - mask_alpha) + mask_rgb[:, :, c] * mask_alpha

🛠 Common Errors & Fixes
❌ Mask Not Found
mask.png NOT FOUND


✔ Fix:

Check filename

Place mask in same folder

❌ Webcam Not Opening

✔ Fix:

cap = cv2.VideoCapture(0)


Try changing camera index:

cv2.VideoCapture(1)

❌ Mask Looks Distorted

✔ Fix:

Use a front-aligned face mask

Avoid side-angle images

🚀 Possible Enhancements

Add eye/nose alignment

Use DNN-based face detection

Add multiple mask options

Use MediaPipe for better accuracy
