from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator

import django.contrib.messages as messages


from .models import Client
from .forms import ClientForm
from propertyApp.models import Propriete, ClientProperty

# Create your views here.
@login_required
def add_client_without_property(request):
    if request.method == 'POST':
        form = ClientForm(request.POST, request.FILES)  
        if form.is_valid():
            client = form.save()

            return redirect("clients:clients_list") 
        else:
            print(form.errors.as_json())
    else:
        form = ClientForm()

    return render(request, 'clients/add_client.html', {'form': form})


    
@login_required
# Ajouter un client proposition de Copilot
def add_client(request, property_id):
    property = get_object_or_404(Propriete, id=property_id)  # Récupère la propriété
    if request.method == 'POST':
        form = ClientForm(request.POST, request.FILES)
        if form.is_valid():
            proprio = form.save()  # Crée le client
            
            property.client = proprio # Associe le client à la propriété
            client_property = ClientProperty(client=proprio, property=property)
            client_property.client_status = proprio.client_status
            
            # je modifie l'état de la propriété
            if client_property.client_status == "locataire" and property.etat == "disponible":
                property.etat = "en location"
                property.save()
            
            
            if client_property.client_status == "acheteur" and property.etat == "disponible":
                property.etat = "vendu"
           
                property.save() 
            
            # Crée une instance de ClientProperty
            client_property.save()
            
            
            
            # return redirect("propertyApp:contratType", property_id=property.id, client_id=proprio.id) 
            return redirect("propertyApp:contratType", property_id=property.id) 
        else:
            print(form.errors.as_json())
    else:
        form = ClientForm()
    return render(request, 'clients/add_client.html', {'form': form, 'property': property})
    


# Modifier un client
@login_required
def edit_client(request, client_id):
    client_obj = get_object_or_404(Client, id=client_id)
    propriete = Propriete.objects.filter(client=client_obj) # Récupère la propriété associée au client
    if propriete.exists():
        for property in propriete:
            print(property.title)
            print("Le statut du client en fonction de cette propriété :", property.client.client_status)
    else:
        property = None
    # Vérifie si le client a une propriété associée
    if property:
        # Si le client a une propriété associée, on peut l'afficher
        print(f"Le client {client_obj.full_name} est associé à la propriété {property}.")
    else:
        # Sinon, on affiche un message ou on gère le cas où il n'y a pas de propriété associée
        print(f"Le client {client_obj.full_name} n'est associé à aucune propriété.")
    # print(property)

    if request.method == 'POST':
        form = ClientForm(request.POST, request.FILES, instance=client_obj)
        if form.is_valid():
            form.save()
            
            print(form.cleaned_data.get('start_date'))
            return redirect("clients:clients_list") 
            # return redirect("propertyApp:Home") 
    else:
        form = ClientForm(instance=client_obj)

    return render(request, 'clients/edit_client.html', {'form': form, 'client': client_obj})



# Supprimer un client
@login_required
def delete_client(request, client_id):
    client_obj = get_object_or_404(Client, id=client_id)
    
    if request.method == "POST":
        client_obj.delete()
        messages.success(request, "Le client a bien été supprimé.")
        
        return redirect('clients:clients_list')

    return render(request, 'clients/clients_list.html', {'client': client_obj})

@login_required
def clients_list(request):
    clients = Client.objects.all().order_by('full_name')
    nombreclients = clients.count()
    
    paginator = Paginator(clients, 8)
    page_number = request.GET.get('page')
    number_of_clients_to_load = paginator.get_page(page_number) 
    
    clients_loaded = len(number_of_clients_to_load)
    
    print(clients_loaded)
    
    context = {
        'clients': number_of_clients_to_load,
        'clients_loaded':clients_loaded,
        'clients_number' : nombreclients
    }
    
    return render(request, 'clients/clients_list.html',context)



@login_required
def client_search_result(request):    
    client_full_name = request.GET.get('full_name')
    clients = Client.objects.filter(full_name__icontains = client_full_name)  
    
    number_of_clients = clients.count()        
    
    print(number_of_clients)
            
    return render(request, 'clients/partials/search_clients.html', {'clients' : clients, 'nombre_de_clients' : number_of_clients})
