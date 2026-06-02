import cv2
import mediapipe as mp

BaseOptions = mp.tasks.BaseOptions
FaceLandmarker = mp.tasks.vision.FaceLandmarker
FaceLandmarkerOptions = mp.tasks.vision.FaceLandmarkerOptions

options = FaceLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path="models/face_landmarker.task"
    )
)

landmarker = FaceLandmarker.create_from_options(options)


def draw_landmark_pair(
    frame,
    landmarks,
    idx1,
    idx2,
    frame_width,
    frame_height,
    color
):
    point1 = landmarks[idx1]
    point2 = landmarks[idx2]

    x1 = int(point1.x * frame_width)
    y1 = int(point1.y * frame_height)

    x2 = int(point2.x * frame_width)
    y2 = int(point2.y * frame_height)

    cv2.circle(frame, (x1, y1), 5, color, -1)
    cv2.circle(frame, (x2, y2), 5, color, -1)

    cv2.line(
        frame,
        (x1, y1),
        (x2, y2),
        color,
        2
    )

    distance = (
        ((x2 - x1) ** 2) +
        ((y2 - y1) ** 2)
    ) ** 0.5

    return distance


camera = cv2.VideoCapture(0)

while True:

    success, frame = camera.read()

    if not success:
        break

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )

    result = landmarker.detect(mp_image)

    if len(result.face_landmarks) > 0:

        frame_height, frame_width, _ = frame.shape

        landmarks = result.face_landmarks[0]

        face_width = draw_landmark_pair(
            frame, landmarks,
            234, 454,
            frame_width, frame_height,
            (0, 255, 0)
        )

        face_height = draw_landmark_pair(
            frame, landmarks,
            10, 152,
            frame_width, frame_height,
            (0, 0, 255)
        )

        eye_distance = draw_landmark_pair(
            frame, landmarks,
            33, 263,
            frame_width, frame_height,
            (255, 255, 0)
        )

        mouth_width = draw_landmark_pair(
            frame, landmarks,
            61, 291,
            frame_width, frame_height,
            (255, 0, 255)
        )

        nose_width = draw_landmark_pair(
            frame, landmarks,
            129, 358,
            frame_width, frame_height,
            (0, 255, 255)
        )

        jaw_width = draw_landmark_pair(
            frame, landmarks,
            172, 397,
            frame_width, frame_height,
            (255, 255, 255)
        )

        eye_to_face_ratio = eye_distance / face_width
        mouth_to_face_ratio = mouth_width / face_width
        nose_to_face_ratio = nose_width / face_width
        jaw_to_face_ratio = jaw_width / face_width

        face_ratio = face_width / face_height

        if face_ratio > 0.90:
            face_shape = "Round"
        elif face_ratio > 0.80:
            face_shape = "Oval"
        else:
            face_shape = "Long"

        cv2.putText(frame, f"Face Width: {int(face_width)}", (20, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"Face Height: {int(face_height)}", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

        cv2.putText(frame, f"Eye Distance: {int(eye_distance)}", (20, 110),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Mouth Width: {int(mouth_width)}", (20, 140),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Nose Width: {int(nose_width)}", (20, 170),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Jaw Width: {int(jaw_width)}", (20, 200),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Face Ratio: {face_ratio:.2f}", (20, 230),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 0), 2)

        cv2.putText(frame, f"Eye Ratio: {eye_to_face_ratio:.2f}", (20, 260),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Mouth Ratio: {mouth_to_face_ratio:.2f}", (20, 290),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Nose Ratio: {nose_to_face_ratio:.2f}", (20, 320),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Jaw Ratio: {jaw_to_face_ratio:.2f}", (20, 350),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        cv2.putText(frame, f"Shape: {face_shape}", (20, 380),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)

    cv2.imshow("Face Landmarker", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()