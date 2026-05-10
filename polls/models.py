from django.db import models
from django.utils import timezone

class Question(models.Model):
    question_text = models.CharField(max_length=200)
    pub_date = models.DateTimeField('date published')
    expire_date = models.DateTimeField('expiration date', null=True, blank=True)
    
    def __str__(self):
        return self.question_text
    
    def is_expired(self):
        if self.expire_date is None:
            return False
        return timezone.now() > self.expire_date

