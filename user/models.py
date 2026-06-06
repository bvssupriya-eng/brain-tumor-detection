import datetime
import os
from django.db import models


def filepath(request,filename):
    old_filename=filename
    timenow=datetime.datetime.now().strftime('%Y%m%d%H:%M:%S')
    filename="%s%s" % (timenow,old_filename)
    return os.path.join('uploads/',filename)
# Create your models here.
class Register(models.Model):
    username=models.CharField(null=False,max_length=50)
    email=models.EmailField(max_length=15)
    password=models.CharField(max_length=500)
    img=models.ImageField(upload_to=filepath,null=True,blank=True)
    
    def __str__(self):
        return f"{self.username}"