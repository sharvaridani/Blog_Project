from django.db import models

class MediaQuerySet(models.QuerySet):
    def audio(self):
        return self.filter(type="Audio")


class MediaManager(models.Manager):
    def get_queryset(self):
        return MediaQuerySet(self.model, using=self._db)

    def audio(self):
        return self.get_queryset().audio()


class Media(models.Model):
    name = models.CharField(max_length=100)
    type = models.CharField(max_length=10)
    format = models.CharField(max_length=10)
    size = models.FloatField()
    duration_secs = models.IntegerField(default=0)

    objects = MediaManager()

    def __str__(self):
        return self.name