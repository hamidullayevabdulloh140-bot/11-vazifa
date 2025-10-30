from django.db import models

class Ads(models.Model):
    title = models.CharField(max_length=200)
    image = models.FileField(upload_to='images')
    desc = models.TextField()
    updated_at = models.DateTimeField(auto_now=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField (default=True)

    class Meta:
        verbose_name = "Ads"
        verbose_name_plural = "Ads"
        ordering = ["-created_at"]

    def __str__(self):
        return self.title