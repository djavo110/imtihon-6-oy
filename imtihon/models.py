from django.db import models

# Create your models here.
class Viloyat(models.Model):
    title = models.CharField(max_length=100)           
    hokimi = models.CharField(max_length=100)          
    aholisoni = models.PositiveIntegerField()          

    def __str__(self):
        return self.title


class Tuman(models.Model):
    title = models.CharField(max_length=100)           
    hokimi = models.CharField(max_length=100)          
    aholisoni = models.PositiveIntegerField()          
    viloyat = models.ForeignKey(Viloyat, on_delete=models.CASCADE, related_name="tumanlar")

    def __str__(self):
        return self.title


class Qishloq(models.Model):
    title = models.CharField(max_length=100)           
    manzili = models.TextField()                       
    aholisoni = models.PositiveIntegerField()          
    mahallalar_soni = models.PositiveIntegerField()    
    tuman = models.ForeignKey(Tuman, on_delete=models.CASCADE, related_name="qishloqlar")

    def __str__(self):
        return self.title

