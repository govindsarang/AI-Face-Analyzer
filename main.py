from face_ratios import get_face_ratios
from face_analyzer import analyze_face
from report_genarator import generate_report
measurements = {
    "face_width": 300,
    "face_height": 350,
    "eye_distance": 140,
    "mouth_width": 160,
    "nose_width": 110,
    "jaw_width": 210
}

ratios = get_face_ratios(
    measurements
)

analysis = analyze_face(
    ratios
)

report = generate_report(
    analysis
)

print(report)



"""
import cv2

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    cv2.imshow("AI Face Analyzer", frame)

    if cv2.waitKey(1) == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()

Start Program
↓
Import OpenCV
↓
Connect to Webcam
↓
Loop Starts
    ↓
    Capture Frame
    ↓
    Display Frame
    ↓
    Check Keyboard
    ↓
    ESC pressed?
       ↓ No
       Repeat Loop
       ↓ Yes
       Exit Loop
↓
Release Webcam
↓
Close Window
↓
End Program
"""
