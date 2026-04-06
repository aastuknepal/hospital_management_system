from django.db import models

# Create your models here.

#Patients

class Patient(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    age = models.IntegerField()
    contact_number = models.CharField(max_length = 15)
    medical_history = models.TextField(blank=True, null=True)
    registration_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    


#Doctors
    
class Doctor(models.Model):

    
    SPECIALIZATION_CHOICES = [
        ('ENT', 'ent'),
        ('Ortho', 'ortho'),
        ('General', 'general'),
        ('Surgeon', 'surgeon'),
    ]


    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    specialization = models.CharField(max_length =150, choices=SPECIALIZATION_CHOICES)
    contact_number = models.TextField(max_length = 15)
    email = models.EmailField(unique = True)


    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name} - {self.specialization}"


#Appointment

class Appointment(models.Model):
    
    #Choices for the status of th appointment

    STATUS_CHOICES = [
        ('Scheduled', 'scheduled'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]


    #Foreign Keys linking Patients to the Doctors

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor  = models.ForeignKey(Doctor,  on_delete=models.CASCADE, related_name='appointments')

    appointment_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Scheduled')
    notes = models.TextField(blank=True, null=True)


    def __str__(self):
        return f"Appointment: {self.patient.first_name} with Dr. {self.doctor.last_name}"