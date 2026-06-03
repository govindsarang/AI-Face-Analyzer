import json
from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST
import base64
import cv2
import numpy as np
from face_pipeline import run_face_pipeline
from face_landmarker_service import detect_face_landmarks
from face_validation import validate_face
from head_position import (calculate_yaw_ratio,calculate_pitch_ratio,validate_face_position)
from analysis.models import FaceAnalysis

def analysis_history(request):

    analyses = FaceAnalysis.objects.all().order_by("-created_at")

    return render(
        request,
        "analysis/history.html",
        {
            "analyses": analyses
        }
    )


def analysis_detail(request, pk):

    analysis = get_object_or_404(FaceAnalysis, pk=pk)

    return render(
        request,
        "analysis/history_detail.html",
        {
            "analysis": analysis
        }
    )


def home(request):
    """Render the home / camera page."""
    return render(request, "analysis/home.html")


def results(request):
    """Render the analysis results page.
    Results data is passed via sessionStorage on the frontend.
    """
    return render(request, "analysis/results.html")


@csrf_exempt
@require_POST
def analyze(request):
    """
    API endpoint: receives a base64 JPEG image from the browser,
    runs face analysis, and returns JSON results.

    NOTE: The face analysis pipeline (run_face_analysis.py and friends)
    is NOT modified here. This view is the Django integration point only.
    Connect the existing pipeline modules here when ready.
    """
    try:
        body = json.loads(request.body)
        image_data = body.get("image", "")
        if not image_data:
            return JsonResponse({"success": False, "error": "No image data received."}, status=400)
        #converting the image data into bytes , the bytes into numpy array and then decoding it into an OpenCV image (BGR format)
        header, encoded = image_data.split(",", 1)
        image_bytes = base64.b64decode(encoded)
        image_array = np.frombuffer(image_bytes,dtype=np.uint8)
        frame = cv2.imdecode(image_array,cv2.IMREAD_COLOR)
        result = detect_face_landmarks(frame)
        face_landmarks = result.face_landmarks

        if len(face_landmarks) == 0:
            return JsonResponse({
                "success": False,
                "error": "No Face Detected"
            })
        if len(face_landmarks) > 1:
            return JsonResponse({
                "success": False,
                "error": "Multiple Faces Detected"
            })
        landmarks = face_landmarks[0]
        frame_height, frame_width = frame.shape[:2]
        # -------------------------
        # Face Size Validation
        # -------------------------

        left_face_x = landmarks[234].x
        right_face_x = landmarks[454].x

        face_width_ratio = abs(
            right_face_x - left_face_x
        )

        face_valid, message = validate_face(
            face_landmarks,
            face_width_ratio
        )

        if not face_valid:
            return JsonResponse({
                "success": False,
                "error": message
            })

        # -------------------------
        # Head Position Validation
        # -------------------------

        left_x = landmarks[234].x
        nose_x = landmarks[1].x
        right_x = landmarks[454].x

        forehead_y = landmarks[10].y
        nose_y = landmarks[1].y
        chin_y = landmarks[152].y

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

        position_valid = validate_face_position(
            yaw_ratio,
            pitch_ratio
        )

        if not position_valid:
            return JsonResponse({
                "success": False,
                "error": "Look Straight At Camera"
            })

        # -------------------------
        # Run AI Pipeline
        # -------------------------

        pipeline_result = run_face_pipeline(
            landmarks,
            frame_width,
            frame_height
        )

        analysis_data = pipeline_result["analysis"]
        symmetry_data = pipeline_result["symmetry_analysis"]

        FaceAnalysis.objects.create(
            face_shape=analysis_data["face_shape"],
            jaw_analysis=analysis_data["jaw"],
            nose_analysis=analysis_data["nose"],
            mouth_analysis=analysis_data["mouth"],
            eye_spacing_analysis=analysis_data["eye_spacing"],
            symmetry_level=symmetry_data["symmetry_level"],
            average_difference=symmetry_data["average_difference"],
            report=pipeline_result["report"]
        )

        pipeline_result["validation"] = {
            "face_detected": True,
            "distance_valid": face_valid,
            "head_position_valid": position_valid,
        }

        return JsonResponse({
            "success": True,
            "data": pipeline_result
        })

        # ----------------------------------------------------------------
        # TODO: Integrate the existing face analysis pipeline here.
        # Example integration (do NOT run yet — connect when pipeline ready):
        #
        # import base64, numpy as np, cv2
        # from face_measurement import get_face_measurements
        # from face_ratios import get_face_ratios
        # from face_analyzer import analyze_face
        # from face_symmetry import calculate_facial_symmetry, analyze_symmetry
        # from face_validation import validate_face
        # from head_position import calculate_yaw_ratio, calculate_pitch_ratio, validate_face_position
        # from report_genarator import generate_report
        #
        # # Decode base64 image
        # header, encoded = image_data.split(",", 1)
        # img_bytes = base64.b64decode(encoded)
        # img_array = np.frombuffer(img_bytes, dtype=np.uint8)
        # frame = cv2.imdecode(img_array, cv2.IMREAD_COLOR)
        #
        # # Run pipeline...
        # ----------------------------------------------------------------

        # Placeholder response — replace with real pipeline output above

    except json.JSONDecodeError:
        return JsonResponse({"success": False, "error": "Invalid JSON payload."}, status=400)
    except Exception as exc:
        return JsonResponse({"success": False, "error": str(exc)}, status=500)