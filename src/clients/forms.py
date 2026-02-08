from django import forms
from .models import Client




class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        
        fields = ['full_name', 'gender', 'marital_status', 'job', 'tel', 'nationality', 'children', 'client_picture', 'contract_image', 'client_status']
        
        widgets = {
            'full_name' : forms.TextInput(attrs={'class': '', 'placeholder': "Entrer le nom complet"}),
            'job' : forms.TextInput(attrs={'class': '', 'placeholder': "Job"}),
            
            
            'tel' : forms.TextInput(attrs={'class': '', 'placeholder': "Entrer le numéro de téléphone"}),
            'nationality' : forms.TextInput(attrs={'class': '', 'placeholder': "Nationalité"}),
            'children' : forms.NumberInput(attrs={'class': '', 'placeholder': "Entrer le nombre d'enfants"}),
            
            
            # 'start_date': forms.TextInput(attrs={'class': '','type': "datetime-local"}),
            # 'end_date' : forms.TextInput(attrs={'class': '','type': "datetime-local"}),
            # 'purchase_date' : forms.TextInput(attrs={'class': '','type': "date"}),
            
            'client_picture' : forms.FileInput(attrs={'class': 'client-picture', }),
            'contract_image' : forms.FileInput(attrs={'class':''}),
        }
        
        
        labels = {
            'full_name' : "Nom du locataire",
            'start_date' : "Entrer la date du début de la location",
            'end_date' : "Entrer la date de fin de la location",
            
            'gender' : "Le genre (Masculin ou féminin)",
            'job' : 'Le job du locataire',
            'tel' : 'Le numéro de téléphone du locataire',
        }
        
    def clean_full_name(self):
        return self.cleaned_data.get('full_name').lower()
    
    def clean_gender(self):
        return self.cleaned_data.get('gender').lower()
    
    def clean_marital_status(self):
        return self.cleaned_data.get('marital_status').lower()
    
    """
    
    def clean(self):
        statut = self.cleaned_data.get('client_status').lower()
        purchase_date = self.cleaned_data.get('purchase_date')
        start_date = self.cleaned_data.get('start_date')
        end_date = self.cleaned_data.get('end_date')
        
        if statut == 'acheteur':
            if purchase_date is None:
                self.add_error("purchase_date", "La date de d'achat ne peut pas être vide si le statut du client est sur : Acheteur")
                
        if statut == 'locataire':
            if start_date is None :          
            # if start_date == "":
                self.add_error('start_date', "La date de début de la location ne peut pas être vide si le statut du client est sur : Locataire")
                
            if end_date is None :        
            # if end_date == "":
                self.add_error('end_date', "La date de fin de la location ne peut pas être vide si le statut du client est sur : Locataire")
    """
    
    
    def clean_job(self):
        return self.cleaned_data.get('job').lower()
        
    def clean_nationality(self):
        return self.cleaned_data.get('nationality').lower()
    
            
        
        
        