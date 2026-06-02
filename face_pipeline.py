from face_measurement import get_face_measurements
from face_ratios import get_face_ratios
from face_analyzer import analyze_face
from face_symmetry import calculate_facial_symmetry
from face_symmetry import analyze_symmetry
from report_genarator import generate_report


def run_face_pipeline(
    landmarks,
    frame_width,
    frame_height
):

    measurements = get_face_measurements(
        landmarks,
        frame_width,
        frame_height
    )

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

    return {
        "measurements": measurements,
        "ratios": ratios,
        "analysis": analysis,
        "symmetry": symmetry,
        "symmetry_analysis": symmetry_analysis,
        "report": report
    }