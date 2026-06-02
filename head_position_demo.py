import cv2
import mediapipe as mp


# -----------------------------
# Helper Functions
# -----------------------------

def calculate_yaw_ratio(left_x, nose_x, right_x):
    left_distance = abs(nose_x - left_x)
    right_distance = abs(right_x - nose_x)

    if right_distance == 0:
        return 0

    return left_distance / right_distance


def calculate_pitch_ratio(forehead_y, nose_y, chin_y):
    face_height = abs(chin_y - forehead_y)
    nose_chin_distance = abs(chin_y - nose_y)

    if face_height == 0:
        return 0

    return nose_chin_distance / face_height


def validate_face_position(yaw_ratio, pitch_ratio):
    yaw_valid = 0.85 <= yaw_ratio <= 1.15
    pitch_valid = 0.40 <= pitch_ratio <= 0.68

    return yaw_valid and pitch_valid


# -----------------------------
# MediaPipe Setup
# -----------------------------

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="models/face_landmarker.task"
    )
)

landmarker = FaceLandmarker.create_from_options(options)


# -----------------------------
# Webcam
# -----------------------------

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

    result = landmarker.detect(mp_image)

    if len(result.face_landmarks) > 0:

        landmarks = result.face_landmarks[0]

        frame_height, frame_width, _ = frame.shape

        # -----------------------------
        # Landmark Selection
        # -----------------------------

        left_face = landmarks[234]
        nose_tip = landmarks[1]
        right_face = landmarks[454]

        forehead = landmarks[10]
        chin = landmarks[152]

        # -----------------------------
        # Convert To Pixels
        # -----------------------------

        left_x = int(left_face.x * frame_width)
        left_y = int(left_face.y * frame_height)

        nose_x = int(nose_tip.x * frame_width)
        nose_y = int(nose_tip.y * frame_height)

        right_x = int(right_face.x * frame_width)
        right_y = int(right_face.y * frame_height)

        forehead_x = int(forehead.x * frame_width)
        forehead_y = int(forehead.y * frame_height)

        chin_x = int(chin.x * frame_width)
        chin_y = int(chin.y * frame_height)

        # -----------------------------
        # Draw Points
        # -----------------------------

        cv2.circle(frame, (left_x, left_y), 5, (0, 255, 0), -1)
        cv2.circle(frame, (nose_x, nose_y), 5, (0, 0, 255), -1)
        cv2.circle(frame, (right_x, right_y), 5, (255, 0, 0), -1)

        cv2.circle(frame, (forehead_x, forehead_y), 5, (255, 255, 0), -1)
        cv2.circle(frame, (chin_x, chin_y), 5, (0, 255, 255), -1)

        # -----------------------------
        # Draw Lines
        # -----------------------------

        cv2.line(
            frame,
            (left_x, left_y),
            (nose_x, nose_y),
            (255, 255, 255),
            2
        )

        cv2.line(
            frame,
            (nose_x, nose_y),
            (right_x, right_y),
            (255, 255, 255),
            2
        )

        cv2.line(
            frame,
            (nose_x, nose_y),
            (chin_x, chin_y),
            (0, 255, 255),
            2
        )

        # -----------------------------
        # Ratios
        # -----------------------------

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

        # -----------------------------
        # Status Text
        # -----------------------------

        if face_position_valid:
            status = "FACE POSITION VALID"
            color = (0, 255, 0)
        else:
            status = "LOOK STRAIGHT AT CAMERA"
            color = (0, 0, 255)

        cv2.putText(
            frame,
            f"Yaw Ratio: {yaw_ratio:.2f}",
            (20, 40),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            f"Pitch Ratio: {pitch_ratio:.2f}",
            (20, 80),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (255, 255, 255),
            2
        )

        cv2.putText(
            frame,
            status,
            (20, 130),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

    cv2.imshow(
        "Head Pose Validation",
        frame
    )

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()