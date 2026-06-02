def validate_face_count(face_landmarks):

    if len(face_landmarks) == 0:
        return (
            False,
            "No Face Detected"
        )

    if len(face_landmarks) > 1:
        return (
            False,
            "Multiple Faces Detected"
        )

    return (
        True,
        "Valid Face"
    )
def validate_face_size(
    face_width_ratio
):

    if face_width_ratio < 0.15:
        return (
            False,
            "The Face is far from the camera , It should be closer to the camera"
        )

    if face_width_ratio > 0.40:
        return (
            False,
            "The Face is too close to the camera , It should be moved back"
        )

    return (
        True,
        "Face Size Valid"
    )
def validate_face(
    face_landmarks,
    face_width_ratio
):

    face_count_valid, message = (
        validate_face_count(
            face_landmarks
        )
    )

    if not face_count_valid:
        return (
            False,
            message
        )

    face_size_valid, message = (
        validate_face_size(
            face_width_ratio
        )
    )

    if not face_size_valid:
        return (
            False,
            message
        )

    return (
        True,
        "Face Validation Passed"
    )