from django.db import models

# Create your models here.
from django.db import models

class FaceAnalysis(models.Model):

    created_at = models.DateTimeField(auto_now_add=True)

    face_shape = models.CharField(max_length=50)

    jaw_analysis = models.CharField(max_length=50)

    nose_analysis = models.CharField(max_length=50)

    mouth_analysis = models.CharField(max_length=50)

    eye_spacing_analysis = models.CharField(max_length=50)

    symmetry_level = models.CharField(max_length=50)

    average_difference = models.FloatField()

    report = models.TextField()