from django.db import models
from Guest.models import *

class tbl_complaint(models.Model):
    complaint_title=models.CharField(max_length=30)
    complaint_content=models.CharField(max_length=30)
    complaint_date=models.DateField(auto_now_add=True)
    complaint_reply=models.CharField(max_length=30,default="pending")
    complaint_status=models.IntegerField(default=0)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)

class tbl_feedback(models.Model):  
    feedback_content=models.CharField(max_length=30)
    feedback_date=models.DateField(auto_now_add=True)
    feedback_reply=models.CharField(max_length=30,default="pending")
    feedback_status=models.IntegerField(default=0)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)  

