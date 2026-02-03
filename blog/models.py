# blog/models.py
from django.db import models

class Post(models.Model):
    TOPIC_CHOICES = [
        ('ai', 'Artificial Intelligence'),
        ('web', 'Web Development'),
        ('cloud', 'Cloud Computing'),
        ('security', 'Cybersecurity'),
        ('mobile', 'Mobile Development'),
        ('data', 'Data Science'),
        ('devops', 'DevOps'),
        ('blockchain', 'Blockchain'),
    ]
    
    title = models.CharField(max_length=200)
    content = models.TextField()
    topic = models.CharField(max_length=20, choices=TOPIC_CHOICES, default='web')
    author = models.CharField(max_length=100, default='Tech Team')
    image_url = models.URLField(max_length=500, blank=True)
    read_time = models.PositiveIntegerField(default=5)  # minutes
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title