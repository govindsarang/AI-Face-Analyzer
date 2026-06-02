import math


def calculate_distance(
    landmarks,
    idx1,
    idx2,
    frame_width,
    frame_height
):

    point1 = landmarks[idx1]
    point2 = landmarks[idx2]

    x1 = int(point1.x * frame_width)
    y1 = int(point1.y * frame_height)

    x2 = int(point2.x * frame_width)
    y2 = int(point2.y * frame_height)

    distance = math.sqrt(
        ((x2 - x1) ** 2) +
        ((y2 - y1) ** 2)
    )

    return distance


def get_face_measurements(
    landmarks,
    frame_width,
    frame_height
):

    face_width = calculate_distance(
        landmarks,
        234,
        454,
        frame_width,
        frame_height
    )

    face_height = calculate_distance(
        landmarks,
        10,
        152,
        frame_width,
        frame_height
    )

    eye_distance = calculate_distance(
        landmarks,
        33,
        263,
        frame_width,
        frame_height
    )

    mouth_width = calculate_distance(
        landmarks,
        61,
        291,
        frame_width,
        frame_height
    )

    nose_width = calculate_distance(
        landmarks,
        129,
        358,
        frame_width,
        frame_height
    )

    jaw_width = calculate_distance(
        landmarks,
        172,
        397,
        frame_width,
        frame_height
    )

    return {
        "face_width": face_width,
        "face_height": face_height,
        "eye_distance": eye_distance,
        "mouth_width": mouth_width,
        "nose_width": nose_width,
        "jaw_width": jaw_width
    }