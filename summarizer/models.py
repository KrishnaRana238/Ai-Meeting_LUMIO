
from django.db import models

class Transcript(models.Model):
	text = models.TextField()
	uploaded_at = models.DateTimeField(auto_now_add=True)

class Summary(models.Model):
	transcript = models.ForeignKey(Transcript, on_delete=models.CASCADE)
	prompt = models.TextField()
	summary_text = models.TextField()
	provider = models.CharField(max_length=50)
	created_at = models.DateTimeField(auto_now_add=True)

class EmailLog(models.Model):
	summary = models.ForeignKey(Summary, on_delete=models.CASCADE)
	recipients = models.TextField()
	sent_at = models.DateTimeField(auto_now_add=True)

# Create your models here.
