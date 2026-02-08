from account.forms import LoginForm, AccountForm, UploadImageForm,PasswordChangeForm,PasswordResetForm, edit_account_form
from account.models import User

from django.core.paginator import Paginator
from django.core.mail import send_mail
from django.utils.crypto import get_random_string
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout,update_session_auth_hash
from django.contrib.auth.decorators import login_required
import django.contrib.messages as messages



# LOGIN
def log_in(request):
    form = LoginForm()
    if request.method == 'POST':
        username = request.POST.get('username').lower()
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('propertyApp:Home')
        else:
            print('no thing')
            messages.error(request, "Nom d'utilisateur ou mot de passe icorrecte")

    return render(request, 'account/login.html', {'form': form})
         



# Ajout d'un membre
@login_required
def add_member(request):
    form = AccountForm()

    if request.method == 'POST':
        form = AccountForm(request.POST,request.FILES)   
        
        if form.is_valid():
            user = User.objects.create_user(
                username = request.POST.get('username').lower() ,
                password = request.POST.get('password'),
                full_name = request.POST.get('full_name').lower(),
                email = request.POST.get('email').lower(),
                job = request.POST.get('job'),
                localisation = request.POST.get('localisation').lower(),
                nationality = request.POST.get('nationality').lower(),
                user_type = request.POST.get('user_type').lower(),
                # is_active = request.POST.get('is_active'),
                image = request.FILES.get('image')
            )
            user.save()
            messages.success(request, 'Un nouvel utilisateur été ajouté')
            return redirect('account:list_members')
        else:
            print(form.errors.as_json())

    return render(request, "account/add_member.html", {"form": form})


# Modifier un membre
@login_required
def edit_profil(request, user_id):
    user = get_object_or_404(User, id=user_id)
    form = AccountForm(instance=user)

    if request.method == 'POST':
        form = edit_account_form(request.POST, instance=user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Vos informations ont été mises à jour avec succès.')
            return redirect('account:list_members')
        else:
            print(form.errors.as_json())
    return render(request, "account/edit_profil.html", {"form": form, "user": user})


# Profil
@login_required
def profil(request):
    members = User.objects.all() 
    return render(request,'account/profil.html',{'members': members})


# La liste des membres
@login_required
def list_members(request):
    members = User.objects.all().order_by('full_name')
    
    # Les variales du paginateur
    paginator = Paginator(members, 8)
    page_number = request.GET.get('page')
    number_of_members_to_load = paginator.get_page(page_number)   
    
    number_of_members = members.count()
    active_members = User.objects.filter(is_active=True).count() 
    
    return render(request, 'account/list_members.html', {'active_members': active_members, 'members' : number_of_members_to_load, 'nombre_de_membres' : number_of_members})




def list_members_2(request):
    members = User.objects.all().order_by('id')
    number_of_members = members.count()
    
    # Les variales du paginateur
    paginator = Paginator(members, 5)
    page_number = request.GET.get('page')
    number_of_members_to_load = paginator.get_page(page_number)
    
    return render(request, 'account/list_members_2.html', {'members' : number_of_members_to_load, 'nombre_de_membres' : number_of_members})



@login_required
def user_search_result(request):    
    user_full_name = request.GET.get('full_name')
    members = User.objects.filter(full_name__icontains = user_full_name)  
    
    
    #    members = User.objects.all() 
    
    # if request.method == "GET":
    #     user_full_name = request.GET.get('full_name')
        
    #     if user_full_name:
    #         members = members.filter(full_name__icontains = user_full_name)
    #         number_of_members = members.count()
    
    # Les variales du paginateur
    # paginator = Paginator(members, 5)
    # page_number = request.GET.get('page')
    # number_of_members_to_load = paginator.get_page(page_number)   
      
    number_of_members = members.count()        
            
    return render(request, 'account/partials/search_members.html', {'members' : members, 'nombre_de_membres' : number_of_members})


# Changer l'image
@login_required
def change_image(request):
    form= UploadImageForm(instance=request.user)
    if request.method=='POST':
        form=UploadImageForm(request.POST,request.FILES,instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('account:profil')

        
    return render(request, 'account/profil.html',{"form": form})

    
    
# Change de mot de passe
@login_required
def change_password(request):
    pass


# Déconnexion
@login_required
def log_out(request):
    logout(request)
    return redirect('account:login')


# Rénitialisation de mot de passe
def password_reset(request):
    if request.method == 'POST':
        form =PasswordResetForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            user = User.objects.get(email=email)
            new_password = get_random_string(8)
            user.set_password(new_password)
            user.save()
            send_mail(
                'Réinitialisation de votre mot de passe',
                f'Votre nouveau mot de passe est: {new_password} veillez changer votre mot de passe apres la   premiere connexion',
                'no-reply@votre-domaine.com',
                [email],
                fail_silently=False,
            )
            messages.success(request, "Un nouveau mot de passe a été envoyé à votre adresse e-mail.")
            return redirect('account:login')
    else:
        form = PasswordResetForm()

    return render(request, 'account/reset_password.html', {'form': form})



# Changer de mot de passe
@login_required
def password_change(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            new_password = form.cleaned_data['new_password']
            request.user.set_password(new_password)
            request.user.save()
            update_session_auth_hash(request, request.user)
            messages.success(request, "Mot de passe changé avec succès.")
            return redirect('account:profil')
    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'account/change_password.html', {'form': form})


# Supprimer un membre
@login_required
def delete_member(request, pk):
    member_obj = get_object_or_404(User, pk=pk)
    
    if request.method == "POST":
        member_obj.delete()
        messages.success(request, "Le membre a bien été supprimé.")
        
        return redirect('account:list_members')

    return render(request, 'account/list_members.html', {'member': member_obj})



@login_required
def change_user_status(request, user_id):
    user = get_object_or_404(User, id=user_id) 
    if request.method == 'POST':
        is_active=request.POST.get("is_active")
        user.is_active = not user.is_active
        user.save()
        return redirect('account:list_members') 
