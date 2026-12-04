from django.conf import settings
from django.db import models

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "applied", "Applied"
        IN_PROGRESS = "in_progress", "In progress"
        INTERVIEW = "interview", "Scheduled interview"
        ASSESSMENT = "assessment", "Scheduled assessment"
        OFFER = "offer", "Offer"
        REJECTED = "rejected", "Rejected"
        WITHDRAWN = "withdrawn", "Withdrawn"

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="applications",
    )
    company = models.CharField(max_length=255)
    position = models.CharField(max_length=255)
    location = models.CharField(max_length=255, blank=True)
    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.APPLIED
    )
    application_date = models.DateField(null=True, blank=True)
    deadline = models.DateField(null=True, blank=True)
    # Free text on purpose: "$60k", "KES 50,000/month", "Unpaid", ...
    salary = models.CharField(max_length=100, blank=True)
    additional_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-application_date", "-created_at"]
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["user", "application_date"]),
        ]

    def __str__(self):
        return f"{self.position} at {self.company}"


