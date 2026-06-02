from face_measurement import calculate_distance
def calculate_facial_symmetry(landmarks,frame_width,frame_height):
    left_face_distance = calculate_distance(landmarks,1,234,frame_width,frame_height)
    right_face_distance = calculate_distance(landmarks,1,454,frame_width,frame_height)
    left_jaw_distance = calculate_distance(landmarks, 1,172,frame_width,frame_height)
    right_jaw_distance = calculate_distance(landmarks,1,397,frame_width,frame_height)
    nose_difference = abs(left_face_distance - right_face_distance)
    jaw_difference = abs(left_jaw_distance - right_jaw_distance)
    return {
        "nose_difference": nose_difference,
        "jaw_difference": jaw_difference
    }
def analyze_symmetry(symmetry):

    nose_difference = symmetry[
        "nose_difference"
    ]

    jaw_difference = symmetry[
        "jaw_difference"
    ]

    average_difference = (
        nose_difference +
        jaw_difference
    ) / 2

    if average_difference < 5:
        symmetry_level = "High Symmetry"

    elif average_difference < 15:
        symmetry_level = "Moderate Symmetry"

    else:
        symmetry_level = "Low Symmetry"

    return {
        "symmetry_level": symmetry_level,
        "average_difference": average_difference
    }



