from django.db import models

class Etudiant(models.Model):
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telephone = models.CharField(max_length=20, blank=True)
    date_inscription = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"{self.prenom} {self.nom}"

class Cours(models.Model):
    nom = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    etudiants = models.ManyToManyField(Etudiant, related_name='cours', blank=True)

    def __str__(self):
        return self.nom
