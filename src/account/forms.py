from django import forms
from django.contrib.auth.hashers import check_password
from account.models import User


class LoginForm(forms.Form):

    email = forms.EmailField(label="Email de connexion")
    password = forms.CharField(label="Mot de passe", widget=forms.PasswordInput())



class AccountForm(forms.ModelForm):

    confirm_password = forms.CharField(label="Confirmer le mot de passe", widget=forms.PasswordInput(attrs={'class': 'main_content__input', 'placeholder': 'Confirmez le mot de passe'}))

    class Meta:
        model = User
        fields = ['full_name', 'username','email','job','tel','localisation','password', 'is_active', 'nationality', 'image', 'user_type']

        widgets = {
            'image':forms.FileInput(),
            # 'user_type':forms.CheckboxInput(),
            'is_active' :forms.CheckboxInput(),
            "localisation": forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Localisation'}),
            "job": forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Job'}),
            "password": forms.PasswordInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez le mot de passe',}),
            'full_name': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre nom complet'}),
            'email': forms.EmailInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre adresse email'}),
            'tel': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre numéro de téléphone'}),
            'username': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez le nom d\'utilisateur'}),
            "nationality": forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Nationalité'}),
        }

    def clean_username(self):
        return self.cleaned_data.get('username').lower()

    def clean_full_name(self):
        return self.cleaned_data.get('full_name').lower()

    def clean_confirm_password(self):
        confirm_password = self.cleaned_data.get('confirm_password')
        password = self.cleaned_data.get('password')

        if confirm_password == password:
            return confirm_password

        self.add_error("confirm_password", 'Les mots de passe ne correspondent pas')
        self.add_error("password", 'Les mots de passe ne correspondent pas')


    
class UploadImageForm(forms.ModelForm):
    class Meta:
        model=User
        fields=[ 'image' ]
            
class Is_activeForm(forms.ModelForm):
    class Meta:
        model=User
        fields=[ 'is_active' ]

class PasswordChangeForm(forms.Form):
    old_password = forms.CharField(widget=forms.PasswordInput, label="Ancien mot de passe")
    new_password = forms.CharField(widget=forms.PasswordInput, label="Nouveau mot de passe")
    confirm_password = forms.CharField(widget=forms.PasswordInput, label="Confirmer le nouveau mot de passe")

    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)

    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        if not check_password(old_password, self.user.password):
            raise forms.ValidationError("L'ancien mot de passe est incorrect.")
        return old_password

    def clean(self):
        cleaned_data = super().clean()
        new_password = cleaned_data.get('new_password')
        confirm_password = cleaned_data.get('confirm_password')

        if new_password and new_password != confirm_password:
            raise forms.ValidationError("Les nouveaux mots de passe ne correspondent pas.")
        return cleaned_data
    

class PasswordResetForm(forms.Form):
    email = forms.EmailField(label="Adresse e-mail", widget=forms.EmailInput(attrs={'placeholder':'Saisissez votre adresse e-mail'}))

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if not User.objects.filter(email=email).exists():
            raise forms.ValidationError("Aucun utilisateur avec cette adresse e-mail.")
        return email



class edit_account_form(forms.ModelForm):
    class Meta:
        model = User
        fields = ['full_name', 'username','email','tel','localisation', 'job', 'nationality']
 
        widgets = {
            "localisation": forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Ta localisation'}),
            'full_name': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre nom complet'}),
            'email': forms.EmailInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre adresse email'}),
            'tel': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez votre numéro de téléphone'}),
            'username': forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'Entrez le nom d\'utilisateur'}),
            "job": forms.TextInput(attrs={'class': 'main_content__input', 'placeholder': 'votre job'}),
       }

    def clean_username(self):
        return self.cleaned_data.get('username').lower()

    def clean_full_name(self):
        return self.cleaned_data.get('full_name').lower() 
    




class UserStatutsForm(forms.ModelForm):
    class Meta:
        model=User
        fields=["is_active"]
        widgets = {
            'is_active' :forms.CheckboxInput()}
    