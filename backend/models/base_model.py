from django.db import models
from django.utils import timezone


class BaseManager(models.Manager):
    """Custom manager for base model"""

    def get_queryset(self):
        """Return all objects"""
        return super().get_queryset()

    def active(self):
        """Return active objects (if you add is_active field later)"""
        return self.get_queryset()

    def created_today(self):
        """Return objects created today"""
        today = timezone.now().date()
        return self.get_queryset().filter(created_at__date=today)

    def created_this_week(self):
        """Return objects created this week"""
        week_start = timezone.now() - timezone.timedelta(days=7)
        return self.get_queryset().filter(created_at__gte=week_start)


class BaseModel(models.Model):
    """
    Abstract base model with common fields and manager.
    All models should inherit from this base model.
    """

    id = models.BigAutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Created At")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Updated At")

    # Custom manager
    objects = BaseManager()

    class Meta:
        abstract = True
        ordering = ["-created_at"]
        get_latest_by = "created_at"

    def __str__(self):
        return f"{self.__class__.__name__} #{self.id}"

    def save(self, *args, **kwargs):
        """Override save to ensure updated_at is always updated"""
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)
