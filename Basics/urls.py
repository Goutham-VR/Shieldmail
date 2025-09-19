from django.urls import path
from Basics import views
urlpatterns = [
    path('Sum/',views.sum,name="Sum"),
    path('Ls/',views.ls,name="Ls"),
    path('Cal/',views.cal,name="Cal"),
    path('Salary/',views.Salary,name="Salary"),
    path('Login/',views.Login,name="Login"),



]
