from django.shortcuts import render, get_object_or_404 ,redirect
from .form import TraiteurForm
from .models import Traiteur

def liste_traiteurs(request):
    traiteurs = Traiteur.objects.all()
    return render(request, 'liste.html', {'traiteurs': traiteurs})

def detail_traiteur(request, id):
    traiteur = get_object_or_404(Traiteur, id=id)
    return render(request, 'detail_traiteur.html',{'traiteur':traiteur})

def ajouter_traiteur(request):
    if request.method == 'POST':
        form = TraiteurForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('liste_traiteur')
    else:
        form = TraiteurForm()
        
    return render(request, 'formulaire.html', {'form': form})
