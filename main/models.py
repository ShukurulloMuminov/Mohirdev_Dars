from django.db import models
from django.db.models import CharField, PositiveIntegerField, DateField, FloatField, Choices


# Create your models here.
class Profile(models.Model):
    ism = CharField(max_length = 100)
    yosh = PositiveIntegerField()
    sana = DateField(auto_now_add = True)

    def __str__(self):
        return self.ism

class Kurs(models.Model):
    nom = CharField(max_length = 100)
    daraja = PositiveIntegerField()
    ustoz = CharField(max_length = 100)
    narx = FloatField()
    chegirma = FloatField(default = 0)

    def __str__(self):
        return self.nom

class Izoh(models.Model):

    profil = models.ForeignKey(Profile, on_delete = models.CASCADE)
    kurs = models.ForeignKey(Kurs, on_delete = models.CASCADE)

    matn = CharField(max_length = 100)
    sana = DateField(auto_now_add = True)
    baho = PositiveIntegerField()

    def __str__(self):
        return self.matn

class Tanlangan(models.Model):
    kurs = models.ForeignKey(Profile, on_delete = models.CASCADE, related_name = "tanlangan_kurs")
    profil = models.ForeignKey(Profile, on_delete = models.CASCADE, related_name = "tanlangan_profile")


    def __str__(self):
        return f"{self.profil}->{self.kurs}"

class Xarid(models.Model):
    profil = models.ForeignKey(Profile, on_delete = models.CASCADE, related_name = "xarid_profil")
    kurs = models.ForeignKey(Profile, on_delete = models.CASCADE ,related_name = "xarid_kurs")
    matn = models.CharField(max_length = 100)
    sana = DateField(auto_now_add = True)

    def __str__(self):
        return f"{self.profil}->{self.kurs}"

