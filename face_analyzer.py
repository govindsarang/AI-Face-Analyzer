def analyze_face_shape(ratios):

    face_ratio = ratios["face_ratio"]

    if face_ratio > 0.90:
        return "Round"

    elif face_ratio > 0.80:
        return "Oval"

    else:
        return "Long"


def analyze_jaw(ratios):

    jaw_to_face_ratio = ratios["jaw_to_face_ratio"]

    if jaw_to_face_ratio > 0.75:
        return "Wide Jaw"

    elif jaw_to_face_ratio > 0.60:
        return "Average Jaw"

    else:
        return "Narrow Jaw"


def analyze_nose(ratios):

    nose_to_face_ratio = ratios["nose_to_face_ratio"]

    if nose_to_face_ratio > 0.45:
        return "Wide Nose"

    elif nose_to_face_ratio > 0.35:
        return "Average Nose"

    else:
        return "Narrow Nose"


def analyze_mouth(ratios):

    mouth_to_face_ratio = ratios["mouth_to_face_ratio"]

    if mouth_to_face_ratio > 0.55:
        return "Wide Mouth"

    elif mouth_to_face_ratio > 0.45:
        return "Average Mouth"

    else:
        return "Narrow Mouth"


def analyze_eye_spacing(ratios):

    eye_to_face_ratio = ratios["eye_to_face_ratio"]

    if eye_to_face_ratio > 0.55:
        return "Wide Eye Spacing"

    elif eye_to_face_ratio > 0.45:
        return "Average Eye Spacing"

    else:
        return "Close Set Eyes"


def analyze_face(ratios):

    return {
        "face_shape": analyze_face_shape(ratios),
        "jaw": analyze_jaw(ratios),
        "nose": analyze_nose(ratios),
        "mouth": analyze_mouth(ratios),
        "eye_spacing": analyze_eye_spacing(ratios)
    }