from django.urls import path,include
from User import views
app_name="User"

urlpatterns = [
    path('Homepage/',views.Homepage,name="Homepage"),
    path('Profile/',views.Profile,name="Profile"),
    path('EditP/',views.EditP,name="EditP"),
    path('Changep/',views.Changep,name="Changep"),
    path('Complaint/',views.Complaint,name="Complaint"),
    path('delcom/<int:did>/',views.delcom,name="delcom"),
    path('Feedback/',views.Feedback,name="Feedback"),
    path('delfeed/<int:did>/',views.delfeed,name="delfeed"),
    path('starred/',views.starred,name='starred'),
    path('send/',views.send,name='send'),
    path('deletemail/<int:id>',views.deletemail,name='deletemail'),
    path('deletedmail/',views.deletedmail,name='deletedmail'),
    path('deletetrashmail/<int:id>',views.deletetrashmail,name='deletetrashmail'),
    path('viewmail/<int:id>',views.viewmail,name='viewmail'),
    path('ajaxmessage/',views.ajaxmessage,name='ajaxmessage'),
    path('ajaxaddfav/',views.ajaxaddfav,name='ajaxaddfav'),
    path('logout/',views.logout,name='Logout'),
]