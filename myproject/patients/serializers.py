from rest_framework import serializers
from .models import Patient, Doctor, Appointment


class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = '__all__'

    
    def validate(self, data):

        """"Check if patient with same first name , last name and contact number already exists"""

        first_name = data.get('first_name')
        last_name = data.get('last_name')
        contact = data.get('contact_number')

        #Check if the exact combination already exists in the Database

        patient_exists = Patient.objects.filter(
            first_name__iexact=first_name,
            last_name__iexact=last_name,
            contact_number = contact
                ).exists()
        if patient_exists:
            raise serializers.ValidationError(
                "A patient with same information is already registed"
            )
        return data


class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = '__all__'



    def validate(self, data):

        first_name = data.get('first_name'),
        contact = data.get('contact_number')

        """Check if the doctor is already registered"""

        doctor_exists = Doctor.objects.filter(
            contact_number = contact

        ).exists()

        if doctor_exists:
            raise serializers.ValidationError(
                "The Doctor is already registered"
            )
        return data
    

class AppointmentSerializer(serializers.ModelSerializer):

    patient_details = PatientSerializer(source='patient', read_only=True)
    doctor_details = DoctorSerializer(source='doctor', read_only=True)
    class Meta:
        model = Appointment
        fields = '__all__'