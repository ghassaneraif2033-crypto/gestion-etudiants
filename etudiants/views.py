from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.db.models.functions import ExtractMonth
from django.db.models import Count
from .models import Etudiant, Cours
from .forms import EtudiantForm

@login_required
def liste_etudiants(request):
    etudiants = Etudiant.objects.all()
    return render(request, 'etudiants/liste.html', {'etudiants': etudiants})

@login_required
def ajouter_etudiant(request):
    if request.method == 'POST':
        form = EtudiantForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste')
    else:
        form = EtudiantForm()
    return render(request, 'etudiants/form.html', {'form': form, 'titre': 'Ajouter'})

@login_required
def modifier_etudiant(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)
    if request.method == 'POST':
        form = EtudiantForm(request.POST, instance=etudiant)
        if form.is_valid():
            form.save()
            return redirect('liste')
    else:
        form = EtudiantForm(instance=etudiant)
    return render(request, 'etudiants/form.html', {'form': form, 'titre': 'Modifier'})

@login_required
def supprimer_etudiant(request, pk):
    etudiant = get_object_or_404(Etudiant, pk=pk)
    if request.method == 'POST':
        etudiant.delete()
        return redirect('liste')
    return render(request, 'etudiants/supprimer.html', {'etudiant': etudiant})

@login_required
def dashboard(request):
    total_etudiants = Etudiant.objects.count()
    total_cours = Cours.objects.count()
    derniers_etudiants = Etudiant.objects.order_by('-date_inscription')[:5]

    data = [0] * 12
    inscriptions = Etudiant.objects.annotate(
        mois=ExtractMonth('date_inscription')
    ).values('mois').annotate(count=Count('id'))
    for item in inscriptions:
        data[item['mois'] - 1] = item['count']

    return render(request, 'etudiants/dashboard.html', {
        'total_etudiants': total_etudiants,
        'total_cours': total_cours,
        'derniers_etudiants': derniers_etudiants,
        'inscriptions_par_mois': data,
    })

from rest_framework import viewsets
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.response import Response
from .serializers import EtudiantSerializer, CoursSerializer

class EtudiantViewSet(viewsets.ModelViewSet):
    queryset = Etudiant.objects.all()
    serializer_class = EtudiantSerializer

class CoursViewSet(viewsets.ModelViewSet):
    queryset = Cours.objects.all()
    serializer_class = CoursSerializer

class CustomAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({'token': token.key, 'username': user.username})
