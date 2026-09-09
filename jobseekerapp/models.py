from django.db import models


class JobseekerProject(models.Model):
    name = models.CharField(max_length=200)
    # Keep the original field name to match existing migrations/schema.
    qulification = models.CharField(max_length=200)
    hobbies = models.TextField()
    skills = models.TextField()
    address = models.TextField()
    profile_photo = models.ImageField(upload_to='profile_pics')

    @property
    def qualification(self):
        return self.qulification

    @qualification.setter
    def qualification(self, value):
        self.qulification = value

    def __str__(self):
        return self.name