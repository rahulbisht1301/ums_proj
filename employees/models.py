from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    position = models.CharField(max_length=100)

    class Meta:
        db_table = 'employee'
        managed = True
        app_label = 'employees'
        # Specify the database
        default_manager_name = 'objects'

    def __str__(self):
        return self.name