from django.db import models
import random, string

def generate_short_code():
    characters = string.ascii_letters + string.digits
    while True:
        short_code = ''.join(random.choices(characters, k=6))
        if not URLMapping.objects.filter(short_code=short_code).exists():
            return short_code

class URLMapping(models.Model):
    original_url = models.URLField()
    short_code = models.CharField(max_length=6, unique=True, default=generate_short_code)

    def __str__(self):
        return f"{self.original_url} -> {self.short_code}"
