from django.db import models

class PingResult(models.Model):
    target_ip = models.CharField(max_length=50)
    latency = models.IntegerField()
    jitter = models.FloatField(default=0)
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.target_ip} - {self.latency}ms"