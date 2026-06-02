def generate_report(analysis,symmetry_analysis):

    report = []

    report.append(
        f"Face Shape: {analysis['face_shape']}"
    )

    report.append(
        f"Jaw Analysis: {analysis['jaw']}"
    )

    report.append(
        f"Nose Analysis: {analysis['nose']}"
    )

    report.append(
        f"Mouth Analysis: {analysis['mouth']}"
    )

    report.append(
        f"Eye Analysis: {analysis['eye_spacing']}"
    )
    report.append(f"Facial Symmetry: {symmetry_analysis['symmetry_level']}")
    """

    report.append(
        f"Nose Symmetry: {symmetry_analysis['nose_difference']}"
    )

    report.append(
        f"Jaw Symmetry: {symmetry_analysis['jaw_difference']}"
    )
    """

    return "\n".join(report)