from django import forms
from .models import Propriete, ImageInfoPreview, Contrat

class ProprieteForm(forms.ModelForm):
    class Meta:
        model = Propriete
        fields = ['title', 'ref', 'statut', 'etat', 'property_type', 'client', 'price', 'superficie', 'adresse', 'description', 'image', 'image2', 'image3', 'image4']
        widgets = {
            'adresse': forms.Textarea(attrs={
                'rows': 2, 
                'cols': 40, 
                'placeholder':"Exemple : \nQuartier St-pierre en diagonale de l'église",
            }),
            'description': forms.Textarea(attrs={
                'rows': 2, 
                'cols': 40, 
                'placeholder':"Exemple : \n4 Chambres, 1 Ascenseur, 2 Douches, 2 Toilletes Garage,... \n \nPour plus d'informations, nous contacter par email bigc@baobab-immo.com en précisant la référence du bien",
            }),
            
            "client": forms.Select(attrs={'class': 'select2'}),
        }
        
    def clean_price(self):
        price = self.cleaned_data.get('price')
        
        if price > 999_999_999_999:
            self.add_error("price", 'Vous ne pouvez pas entrer un nombre plus grand que 999 999 999 999')

        return price
    

    def clean(self):
        etat_maison = self.cleaned_data.get('etat')
        client = self.cleaned_data.get('client')
        
        if etat_maison == 'en location':            
            if client is None:                
                self.add_error("client", "Le champ client ne peut pas être vide si l'état de la propriété est sur : en location")
                
        elif etat_maison == 'vendu':            
            if client is None:                
                self.add_error("client", "Le champ client ne peut pas être vide si l'état de la propriété est sur : vendu")
        
        else:                     
            if client is not None:   
                self.add_error("client", "Vous ne pouvez pas ajouter de client si l'état de la propriété est sur : disponible")
        
    
    
class AddImgForm(forms.ModelForm):
    class Meta:
        model = ImageInfoPreview
        fields = ['imageInfo']
    
 
 
# class ModePayementChoiceForm(forms.Form):
    mode_payement_choice = forms.ChoiceField(
        choices=[
            ('cash', 'Cash'),
            ('credit', 'Crédit'),
            ('autre', 'Autre'),
        ],
        widget=forms.RadioSelect,
        label="Mode de paiement"
    )


class ContratTypeForm(forms.Form):
    contrat_type = forms.ChoiceField(
        choices=[
            ('bail', 'Contrat de bail'),
            ('vente', 'Contrat de vente'),
        ],
        widget=forms.RadioSelect,
        label="Type de contrat"
    )
    
class ContratForm(forms.ModelForm):
    class Meta:
        model = Contrat
        fields = ['client','payement_date_type', 'contrat_type', 'mode_payement_choice', "start_date", "end_date", 'purchase_date', 'fixed_or_deadline_or_aquisition_date','contrat']
        widgets = {
            # 'start_date': forms.TextInput(attrs={'class': '','type': "datetime-local"}),
            # 'end_date' : forms.TextInput(attrs={'class': '','type': "datetime-local"}),

            'start_date': forms.DateInput(attrs={'class': 'dates', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'dates', 'type': 'date'}),
            'purchase_date' : forms.DateInput(attrs={'class': 'dates', 'type': 'date'}),
            'fixed_or_deadline_or_aquisition_date' : forms.DateInput(attrs={'class': 'dates', 'type': 'date'}),
            'property': forms.TextInput(attrs={'disabled': True}),
            'client': forms.TextInput(attrs={'disabled': True, 'value': Contrat.client if Contrat.client else ''}),
            
            'contrat': forms.FileInput(attrs={'accept': '.pdf,.doc,.docx, .jpg, .jpeg, .avif, .png', 'multiple': False}),
        }
        
    payement_date_type = forms.ChoiceField(
        choices=[
            ('fixed_date', 'Paiement à date fixe'),
            ('before_deadline', 'Paiement avant une échéance'),
        ],
        widget=forms.RadioSelect,
        label="Type de date de paiement",
        required=False  # <-- AJOUTE CETTE LIGNE
    )

    
    # mode_payement_choice = forms.ChoiceField(
    #     choices=[
    #         ('cash', 'Espèces'),
    #         ('cheque', 'Chèque'),  
    #         ('virement', 'Virement bancaire'),
    #     ],
    #     widget=forms.RadioSelect,
    #     label="Mode de paiement"
    # )

"""
        Salut ! Utiliser des inputs radio avec Django est simple et se fait principalement via les Django Forms. Voici un guide clair étape par étape pour t’y retrouver facilement :

🎯 Objectif :
Créer un formulaire avec des boutons radio dans Django (ex : choix du genre, d’une option, etc.).

✅ Étapes de base
1. Définir les choix possibles
Tu définis une liste de tuples pour tes options :

python
Copier
Modifier
# forms.py
from django import forms

CHOIX_GENRE = [
    ('H', 'Homme'),
    ('F', 'Femme'),
    ('A', 'Autre'),
]
2. Créer le Formulaire Django avec RadioSelect
python
Copier
Modifier
class ProfilForm(forms.Form):
    nom = forms.CharField(label="Nom")
    genre = forms.ChoiceField(
        label="Genre",
        choices=CHOIX_GENRE,
        widget=forms.RadioSelect
    )
✅ Ici, widget=forms.RadioSelect indique à Django d’afficher les options sous forme de boutons radio.

3. Utiliser le formulaire dans la vue
python
Copier
Modifier
# views.py
from django.shortcuts import render
from .forms import ProfilForm

def formulaire_view(request):
    if request.method == 'POST':
        form = ProfilForm(request.POST)
        if form.is_valid():
            # traitement des données
            nom = form.cleaned_data['nom']
            genre = form.cleaned_data['genre']
            # (exemple : sauvegarder ou rediriger)
    else:
        form = ProfilForm()

    return render(request, 'mon_app/formulaire.html', {'form': form})
4. Afficher le formulaire dans le template
html
Copier
Modifier
<!-- formulaire.html -->
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Envoyer</button>
</form>
💡 Tu peux aussi personnaliser l’affichage pour styliser les boutons radio :

html
Copier
Modifier
<!-- version personnalisée -->
<form method="post">
  {% csrf_token %}
  <p>{{ form.nom.label_tag }} {{ form.nom }}</p>

  <p>{{ form.genre.label }}</p>
  {% for radio in form.genre %}
      <label>{{ radio.tag }} {{ radio.choice_label }}</label><br>
  {% endfor %}

  <button type="submit">Envoyer</button>
</form>
🔄 Exemple de rendu HTML généré
html
Copier
Modifier
<input type="radio" name="genre" value="H"> Homme<br>
<input type="radio" name="genre" value="F"> Femme<br>
<input type="radio" name="genre" value="A"> Autre<br>
🔧 Bonus : Utilisation avec un ModelForm
Si tu travailles avec un modèle Django :

python
Copier
Modifier
# models.py
class Profil(models.Model):
    GENRE_CHOICES = [
        ('H', 'Homme'),
        ('F', 'Femme'),
        ('A', 'Autre'),
    ]
    nom = models.CharField(max_length=100)
    genre = models.CharField(max_length=1, choices=GENRE_CHOICES)
python
Copier
Modifier
# forms.py
class ProfilModelForm(forms.ModelForm):
    class Meta:
        model = Profil
        fields = ['nom', 'genre']
        widgets = {
            'genre': forms.RadioSelect
        }
Si tu veux, je peux te générer un exemple de projet Django complet avec ce formulaire 👇. Tu veux ?



Vous avez dit :
Okay, et maintenant, si on veut récuper le genre, on fait comment ??

Dans la vue !!


Par exemple, si la valeur du genre est f (pour femme), il affiche "Bonjour Mme (nom de la Dame)" et, si c'est un h (pour homme), il affiche : "Bonjour Mr (nom du Monsieur)"

ChatGPT a dit :
C’est super simple ! Il suffit de récupérer la valeur du champ genre dans ton formulaire et de l'utiliser dans ta vue pour afficher un message personnalisé en fonction du genre.

Voici comment procéder :

📝 1. Récupérer la valeur du genre dans la vue
Si tu veux afficher un message personnalisé selon le genre, tu peux récupérer la valeur dans form.cleaned_data['genre'] après la validation du formulaire.

Voici une version complète de la vue qui fait ça :

python
Copier
Modifier
# views.py
from django.shortcuts import render
from .forms import ProfilForm

def formulaire_view(request):
    message = ""
    if request.method == 'POST':
        form = ProfilForm(request.POST)
        if form.is_valid():
            # Récupération des données du formulaire
            nom = form.cleaned_data['nom']
            genre = form.cleaned_data['genre']

            # Vérification du genre et création du message approprié
            if genre == 'H':
                message = f"Bonjour M. {nom}"
            elif genre == 'F':
                message = f"Bonjour Mme {nom}"
            else:
                message = f"Bonjour {nom}, vous avez choisi un genre non défini."

    else:
        form = ProfilForm()

    return render(request, 'mon_app/formulaire.html', {'form': form, 'message': message})
👀 2. Afficher le message dans le template
Dans ton template, tu peux afficher ce message après soumission du formulaire. Par exemple :

html
Copier
Modifier
<!-- formulaire.html -->
<form method="post">
  {% csrf_token %}
  {{ form.as_p }}
  <button type="submit">Envoyer</button>
</form>

{% if message %}
  <p>{{ message }}</p>
{% endif %}
🔄 Explication :
form.cleaned_data['genre'] : Une fois que le formulaire est validé, Django nettoie les données et les met dans cleaned_data, donc tu peux y accéder facilement avec form.cleaned_data['genre'].

En fonction de la valeur de genre, tu utilises un if pour personnaliser le message. Par exemple :

Si le genre est 'H', tu affiches "Bonjour M. [nom]".

Si c’est 'F', tu affiches "Bonjour Mme [nom]".

🚀 Résultat final :
Lorsque l'utilisateur soumet le formulaire, il verra soit :

"Bonjour M. [Nom]" si le genre est "H".

"Bonjour Mme [Nom]" si le genre est "F".

Un message par défaut si le genre est autre chose (ou non défini).

Tu peux aussi ajouter des conditions supplémentaires pour personnaliser encore plus l'affichage (par exemple, pour des messages généraux ou pour traiter d'autres types de genre).

Si tu veux tester cela, n'hésite pas à le faire dans ton projet et me dire si tout fonctionne comme prévu ! 😉
        """