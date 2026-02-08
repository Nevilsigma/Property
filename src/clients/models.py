from django.db import models

# Create your models here.
class Client(models.Model):
    CLIENT_GENDER =[
        ('masculin', 'MASCULIN'),
        ('féminin', 'FÉMININ'),
    ] 
    
    CLIENT_MARITAL_STATUS = [
        ('célibataire', 'CÉLIBATAIRE'),
        ('marié(e)', 'MARIÉ(E)'),
        ('divorcé(e)', 'DIVORCÉ(E)'),
    ]
    
    CLIENT_STATUS = [
        ('locataire', 'LOCATAIRE'), 
        ('acheteur', 'ACHETEUR')
    ]
    
    
    full_name = models.CharField(max_length=200)
    
    gender = models.CharField(max_length=15, choices=CLIENT_GENDER, default='masculin')
    marital_status = models.CharField(max_length=15, choices=CLIENT_MARITAL_STATUS, default='célibataire')
    client_status = models.CharField(max_length=15, choices=CLIENT_STATUS, default='locataire')


    children = models.IntegerField(default=0, null=True) 
    job = models.CharField(max_length=100, blank=True)
    tel= models.CharField(blank=True, null=True, max_length=30)
    nationality = models.CharField(max_length=50, blank=True, null=True)
    
    client_picture = models.ImageField(upload_to='client_picture', blank=True)
    contract_image = models.FileField(upload_to='contract_image/%Y/%m/%d/', blank=True)
    

    def __str__(self):
        return f"{self.full_name}"    
    
