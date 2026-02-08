from django.db import models
from django.urls import reverse




from account.models import User
from clients.models import Client


# Create your models here.

class Propriete(models.Model):
    PROPERTY_TYPE_CHOICES = [
        ('maison', 'Maison'),
        ('appartement', 'Appartement'),
    ]
    
    etats_maison =[
        ('disponible', 'Disponible'),
        ('en location', 'En Location'),
        ('vendu', 'Vendu'),
    ]  
    
    statuts_maison =[
        ('à louer', 'A louer'),
        ('à vendre', 'A vendre'),
    ]    
    
    
    title = models.CharField(max_length=200)
    ref = models.CharField(max_length=20, unique=True)
    description = models.TextField()
    price = models.IntegerField(blank=True,)
    statut = models.CharField(max_length=15, choices=statuts_maison, default='')
    etat = models.CharField(max_length=15, choices=etats_maison, default='disponible')
    property_type = models.CharField(max_length=50, choices=PROPERTY_TYPE_CHOICES, default='maison')
    
    image = models.ImageField(upload_to='properties_image', blank=True)
    image2 = models.ImageField(upload_to='properties_image', blank=True)
    image3 = models.ImageField(upload_to='properties_image', blank=True)
    image4 = models.ImageField(upload_to='properties_image', blank=True)   
     
    superficie = models.DecimalField(max_digits=6, decimal_places=2, blank=True, null=True)
    adresse = models.TextField(max_length=250) 
    date_added = models.DateTimeField(auto_now_add=True)
    date_updated = models.DateTimeField(auto_now=True)
    is_delete = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='proprietes', blank=True)
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, related_name='client', blank=True, null=True,)
    
    
    
    def __str__(self):
        return f"{self.title}" 
    
    
class ClientProperty(models.Model):
    STATUTS_CLIENT=[
        ('locataire', 'LOCATAIRE'),
        ('acheteur', 'ACHETEUR'),
    ]  
        
    client_status = models.CharField(max_length=15, choices=STATUTS_CLIENT, default='locataire')
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, related_name='status', blank=True, )
    property = models.ForeignKey(Propriete, on_delete=models.SET_NULL, null=True, related_name='propriete_status', blank=True, )
    


class EtatDesLieux(models.Model):
    property = models.ForeignKey(Propriete, related_name='etat_des_lieux', on_delete=models.CASCADE)
    check_in_images = models.ImageField( null=True, blank=True)
    check_out_images = models.ImageField(null=True, blank=True)
    description = models.TextField()

    def __str__(self):
        return f"Etat des lieux for {self.property}"
    
    
    

class Paiement(models.Model):
    property = models.ForeignKey(Propriete, related_name='paiements', on_delete=models.CASCADE)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_date = models.DateField()
    tenant_name = models.CharField(max_length=200)

    def __str__(self):
        return f"Payment of {self.amount} for {self.property}"
    
    
    
# La table d'information de l'image
class ImageInfoPreview(models.Model):
    imageInfo = models.ImageField(upload_to='imageInfo')
    house = models.ForeignKey(Propriete, on_delete=models.CASCADE, related_name='imagesInfo') 


# La table de contrat de bail
class Contrat(models.Model):
    # Choix du mode de paiement
    MODE_PAYEMENT_CHOICES = [
        ('cash', 'Espèces'),
        ('cheque', 'Chèque'),
        ('virement', 'Virement bancaire'),
    ]

    # Choix du type de date de paiement
    PAYEMENTS_DATE_TYPE = [
        ('fixed_date', 'Paiement à date fixe'),
        ('before_deadline', 'Paiement avant une échéance'),
    ]
    
    
    titre = models.CharField(max_length=255)
    property = models.ForeignKey(Propriete, related_name='contrats_de_bail', on_delete=models.CASCADE)
    client = models.ForeignKey(Client, related_name='contrats_de_bail', on_delete=models.CASCADE)
    contrat_type = models.CharField(max_length=50, choices=[('bail', 'Bail'), ('vente', 'Vente')], default='bail', blank=True, null=True)
    payement_date_type = models.CharField(max_length=15, choices=PAYEMENTS_DATE_TYPE, default='', blank=True, null=True)
    mode_payement_choice = models.CharField(max_length=15, choices=MODE_PAYEMENT_CHOICES, default='', blank=True, null=True)


    """
        contract_number = models.CharField(max_length=50, unique=True)
        rent_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
        deposit_amount = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
        renewal_option = models.BooleanField(default=False)
        renewal_terms = models.TextField(null=True, blank=True)
        termination_notice_period = models.IntegerField(null=True, blank=True, help_text="Notice period in days for termination")
    """
    
    duration_months = models.IntegerField(null=True, blank=True)    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
 
    # Dates pour le contrat
    start_date = models.DateTimeField(null=True, blank=True)
    end_date = models.DateTimeField(null=True, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    fixed_or_deadline_or_aquisition_date = models.DateField(null=True, blank=True)
    
    
    contrat = models.ImageField(null=True, blank=True)
    


    def __str__(self):
        return f"Contrat de la propriété {self.property} - {self.property.client} ({self.contrat_type})"


# La table de notification
class Notification(models.Model):    
    CATEGORY_CHOICES = [
        ('add', 'Ajout'),
        ('edit', 'Modification'),
        ('delete', 'Suppression'),
    ]
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='user_notifications')
    property = models.ForeignKey(Propriete, on_delete=models.CASCADE, related_name='property_notifications', blank=True, null=True)
    message = models.TextField(blank=True, max_length=255)
    category = models.CharField(max_length=10, choices=CATEGORY_CHOICES, default='add')
    is_read = models.BooleanField(default=False)
    # is_archived = models.BooleanField(default=False)
    is_favorite = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Notification {self.pk} de type '{self.category}' pour la propriété {self.property.title } le {self.created_at.strftime('%d-%m-%Y à %H:%M:%S')}"