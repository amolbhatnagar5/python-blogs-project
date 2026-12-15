from django.db import models

# Create your models here.
class users(models.Model):
    recid = models.AutoField(primary_key=True)
    name = models.CharField(max_length =250)
    username  = models.CharField(max_length=50)
    email     = models.CharField(max_length=250)
    password  = models.CharField(max_length=50)
    added_on  = models.DateTimeField()
    status    = models.CharField(max_length=1,default=1)

    class Meta:
        db_table = "users"


class blogs(models.Model):
    recid = models.AutoField(primary_key=True)
    users_recid = models.IntegerField()
    title       = models.CharField(max_length=500)
    type        = models.CharField(max_length=250)
    description = models.TextField()
    added_on    = models.DateTimeField()
    status      = models.CharField(max_length=1,default=1)

    
    class Meta:
        db_table = "blogs"