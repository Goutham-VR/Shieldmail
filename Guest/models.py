from django.db import models
from Admin.models import tbl_district,tbl_place


# Create your models here.
class tbl_user(models.Model):
    user_name=models.CharField(max_length=30)
    user_contact=models.CharField(max_length=30)
    user_address=models.CharField(max_length=30)
    user_password=models.CharField(max_length=30) 
    user_email=models.CharField(max_length=30) 
    user_dob=models.CharField(max_length=30) 
    user_place=models.ForeignKey(tbl_place,on_delete=models.CASCADE)
    user_photo=models.FileField(upload_to="Assets/Files/User/",null=True)
    user_proof=models.FileField(upload_to="Assets/Files/User/",null=True)
    user_status=models.IntegerField(default=0)
    user_key = models.CharField(max_length=44, blank=True, null=True)
    ip_address=models.CharField(max_length=45)
    registered_at=models.DateTimeField(auto_now_add=True)
    last_login=models.DateTimeField(null=True)

class tbl_mail(models.Model):
    mail_subject = models.CharField(max_length=30)
    mail_status = models.IntegerField(default=0)
    mail_date = models.DateField(auto_now_add=True)
    mail_time = models.TimeField(auto_now_add=True)
    mail_content = models.BinaryField(max_length=10000)
    user_from = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='mails_sent',null=True)
    user_to = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='mails_received',null=True)

# class tbl_keys(models.Model):
#     key_name = models.CharField(max_length=100)
#     user_from = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='keys_sent',null=True)
#     user_to = models.ForeignKey(tbl_user, on_delete=models.CASCADE, related_name='keys_received',null=True)

class tbl_wishlist(models.Model):
    mail=models.ForeignKey(tbl_mail,on_delete=models.CASCADE)
    user=models.ForeignKey(tbl_user,on_delete=models.CASCADE)


