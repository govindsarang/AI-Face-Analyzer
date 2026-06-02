import cv2
import mediapipe as mp

from face_measurement import get_face_measurements
from face_ratios import get_face_ratios
from face_analyzer import analyze_face
from report_genarator import generate_report
from face_symmetry import calculate_facial_symmetry
from face_symmetry import analyze_symmetry
from face_validation import validate_face 
from head_position import (
    calculate_yaw_ratio,
    calculate_pitch_ratio,
    validate_face_position
)


# ----------------------------------
# MediaPipe Setup
# ----------------------------------

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="models/face_landmarker.task"
    )
)

landmarker = FaceLandmarker.create_from_options(
    options
)


# ----------------------------------
# Webcam
# ----------------------------------

camera = cv2.VideoCapture(0)

while True:

    success, frame = camera.read()

    if not success:
        break

    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    result = landmarker.detect(
        mp_image
    )

    if len(result.face_landmarks) > 0:

        landmarks = result.face_landmarks[0]

        frame_height, frame_width, _ = frame.shape

        # -----------------------------
        # Face Validation First
        # -----------------------------

        measurements = get_face_measurements(
            landmarks,
            frame_width,
            frame_height
        )

        face_width_ratio = (
            measurements["face_width"] / frame_width
        )

        is_valid, validation_message = (
            validate_face(
                result.face_landmarks,
                face_width_ratio
            )
        )

        if not is_valid:

            cv2.putText(
                frame,
                validation_message,
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 0, 255),
                2
            )

        else:

            # -----------------------------
            # Head Pose Validation
            # -----------------------------

            left_face = landmarks[234]
            nose_tip = landmarks[1]
            right_face = landmarks[454]

            forehead = landmarks[10]
            chin = landmarks[152]

            left_x = int(left_face.x * frame_width)
            nose_x = int(nose_tip.x * frame_width)
            right_x = int(right_face.x * frame_width)

            forehead_y = int(forehead.y * frame_height)
            nose_y = int(nose_tip.y * frame_height)
            chin_y = int(chin.y * frame_height)

            yaw_ratio = calculate_yaw_ratio(
                left_x,
                nose_x,
                right_x
            )

            pitch_ratio = calculate_pitch_ratio(
                forehead_y,
                nose_y,
                chin_y
            )

            face_position_valid = validate_face_position(
                yaw_ratio,
                pitch_ratio
            )

            if not face_position_valid:

                cv2.putText(
                    frame,
                    "LOOK STRAIGHT AT CAMERA",
                    (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 0, 255),
                    2
                )

            else:

                ratios = get_face_ratios(
                    measurements
                )

                analysis = analyze_face(
                    ratios
                )

                symmetry = calculate_facial_symmetry(
                    landmarks,
                    frame_width,
                    frame_height
                )

                symmetry_analysis = analyze_symmetry(
                    symmetry
                )

                report = generate_report(
                    analysis,
                    symmetry_analysis
                )

                report_lines = report.split("\n")

                y = 40

                for line in report_lines:

                    cv2.putText(
                        frame,
                        line,
                        (20, y),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.6,
                        (0, 255, 0),
                        2
                    )

                    y += 35

    else:

        cv2.putText(
            frame,
            "NO FACE DETECTED",
            (20, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            2
        )

    cv2.imshow(
        "AI Face Analyzer V1",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()