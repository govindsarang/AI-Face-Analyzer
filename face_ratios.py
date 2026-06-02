def get_face_ratios(measurements):

    face_width = measurements["face_width"]
    face_height = measurements["face_height"]
    eye_distance = measurements["eye_distance"]
    mouth_width = measurements["mouth_width"]
    nose_width = measurements["nose_width"]
    jaw_width = measurements["jaw_width"]

    face_ratio = face_width / face_height

    eye_to_face_ratio = (
        eye_distance / face_width
    )

    mouth_to_face_ratio = (
        mouth_width / face_width
    )

    nose_to_face_ratio = (
        nose_width / face_width
    )

    jaw_to_face_ratio = (
        jaw_width / face_width
    )

    return {
        "face_ratio": face_ratio,
        "eye_to_face_ratio": eye_to_face_ratio,
        "mouth_to_face_ratio": mouth_to_face_ratio,
        "nose_to_face_ratio": nose_to_face_ratio,
        "jaw_to_face_ratio": jaw_to_face_ratio
    }