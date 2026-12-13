from django.db import models


class Contact(models.Model):
    full_name = models.CharField(max_length=122)
    email_address = models.CharField(max_length=122)
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=100, default='')
    your_message = models.TextField()

    def __str__(self):
        return self.full_name