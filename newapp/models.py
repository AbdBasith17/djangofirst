from django.db import models

class Departments(models.Model):
    dep_name = models.CharField(max_length=100)
    dep_descripotion = models.TextField()

    def __str__(self):
        return self.dep_name

class Doctors(models.Model):
    doc_name = models.CharField(max_length=220)
    doc_spec = models.CharField(max_length=220)
    dep_name = models.ForeignKey(Departments, on_delete=models.CASCADE)
    doc_image = models.ImageField(upload_to="doctors")
    def __str__(self):
        return 'DR ' + self.doc_name + ' - (' + self.doc_spec + ')'
        
class Booking(models.Model):
    patient_name = models.CharField(max_length=220)
    patient_phone = models.CharField(max_length=12)
    patient_email= models.EmailField()
    select_Doc = models.ForeignKey(Doctors,on_delete=models.CASCADE)
    booking_date = models.DateField()
    book_on = models.DateField(auto_now=True)
    def __str__(self):
        return 'Patient: ' + self.patient_name 