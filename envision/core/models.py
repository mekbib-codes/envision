from django.db import models

class UploadedImage(models.Model):
    image = models.ImageField(upload_to='media/uploads/')
    caption = models.TextField(blank=True, null=True)
    identified_issues = models.JSONField(blank=True, null=True)
    enhanced_image = models.ImageField(upload_to='enhanced/', blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Image {self.id} - {self.image.name}"
