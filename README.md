# AI Face Analyzer

An AI-powered facial analysis web application built using **Python, OpenCV, MediaPipe, and Django**. The application captures a user's face through a webcam, performs landmark-based facial analysis, validates face positioning, calculates facial measurements and ratios, analyzes facial symmetry, and generates a structured facial report.

---

## Project Overview

AI Face Analyzer is a learning-driven Computer Vision project that combines facial landmark detection with modern web development.

The primary objective of this project was to understand how facial analysis systems work internally while gaining hands-on experience with:

- Computer Vision
- Face Landmark Detection
- Facial Geometry
- Facial Symmetry Analysis
- Django Backend Development
- Frontend Development using HTML, CSS, and JavaScript
- AI Pipeline Integration
- Git & GitHub Version Control

This project was built from scratch as a practical learning journey and gradually evolved into a complete web-based facial analysis system.

---

## Features

### Face Detection
- Detects faces using MediaPipe Face Landmarker.
- Prevents analysis when no face is detected.
- Detects multiple faces and blocks invalid analysis.

### Face Position Validation
- Validates whether the user is facing the camera correctly.
- Uses facial landmarks to determine head orientation.
- Ensures proper alignment before analysis.

### Distance Validation
- Detects whether the face is:
  - Too close to the camera
  - Too far from the camera
  - Properly positioned for analysis

### Facial Measurements
Calculates important facial measurements including:

- Face Width
- Face Height
- Eye Distance
- Mouth Width
- Nose Width
- Jaw Width

### Facial Ratio Analysis
Generates facial proportions such as:

- Face Ratio
- Eye-to-Face Ratio
- Mouth-to-Face Ratio
- Nose-to-Face Ratio
- Jaw-to-Face Ratio

### Face Shape Analysis
Classifies facial structure using calculated ratios.

Examples:
- Round Face
- Oval Face
- Long Face

### Feature Analysis
Analyzes:

- Jaw Structure
- Nose Width
- Mouth Width
- Eye Spacing

### Facial Symmetry Analysis
Evaluates facial balance using landmark distances.

Provides:
- Symmetry Level
- Average Symmetry Difference

### Report Generation
Generates a human-readable summary report from the complete facial analysis pipeline.

---

## Technologies Used

### Backend
- Python
- Django

### Computer Vision & AI
- OpenCV
- MediaPipe Face Landmarker

### Frontend
- HTML
- CSS
- JavaScript

### Version Control
- Git
- GitHub

---

## System Workflow

1. User starts the webcam.
2. A frame is captured from the browser.
3. Django receives the image.
4. OpenCV converts the image into a processable frame.
5. MediaPipe detects facial landmarks.
6. Face validation checks are performed.
7. Head position validation is performed.
8. Facial measurements are calculated.
9. Facial ratios are generated.
10. Facial symmetry is analyzed.
11. A facial report is generated.
12. Results are displayed through the web interface.

---

## Learning Outcomes

This project was developed as a practical learning experience to gain a deeper understanding of AI-powered facial analysis systems.

### Computer Vision
- Image processing with OpenCV
- Webcam frame handling
- Facial landmark detection
- Geometric facial measurements
- Symmetry calculations

### MediaPipe
- Face Landmarker integration
- Facial landmark indexing
- Landmark-based feature extraction
- Facial geometry analysis

### Django
- Project architecture
- URL routing
- Views
- Templates
- Static files
- API endpoint creation
- Frontend-backend integration

### Frontend Development
- Camera access through browser APIs
- HTML5 Canvas image capture
- JavaScript Fetch API
- Dynamic UI updates
- Results visualization

### Software Engineering
- Modular project design
- Pipeline-based architecture
- Git version control
- GitHub project management

---

## Project Structure

```text
AI-Face-Analyzer/
│
├── analysis/
├── face_analyzer.py
├── face_measurement.py
├── face_pipeline.py
├── face_ratios.py
├── face_symmetry.py
├── face_validation.py
├── head_position.py
├── report_genarator.py
├── face_landmarker_service.py
├── manage.py
└── README.md
```

---


## Author

**Govind Sarang**

Built as a hands-on learning project to explore Computer Vision, OpenCV, MediaPipe, Django, and AI-powered facial analysis through practical implementation.
