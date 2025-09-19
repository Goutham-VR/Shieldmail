from django.urls import path,include
from Admin import views
app_name="Admin"
urlpatterns = [
    path('District/',views.District,name="District"),
    path('deldis/<int:did>/',views.deldis,name="deldis"),
    path('editdis/<int:eid>/',views.editdis,name="editdis"),

    path('Category/',views.Category,name="Category"),
    path('dtcat/<int:did>/',views.dtcat,name="dtcat"),
    path('editcat/<int:eid>/',views.editcat,name="editcat"),

    path('Place/',views.Place,name="Place"),
     path('dtplc/<int:did>/',views.dtplc,name="dtplc"),
     path('editplc/<int:eid>/',views.editplc,name="editplc"),

    path('Subc/',views.Subc,name="Subc"),
    path('dtsub/<int:did>/',views.dtsub,name="dtsub"),
    path('editsub/<int:eid>/',views.editsub,name="editsub"),


    path('Admin/',views.Admin,name="Admin"),
    path('dtadmin/<int:did>/',views.dtadmin,name="dtadmin"),

    path('list/',views.user,name="list"),

    path('Homepage/',views.Homepage,name="Homepage"),

    path('Complaint/',views.Complaint,name="Complaint"),
    path('Reply/<int:rid>/',views.Reply,name="Reply"),
    
    path('Feedback/',views.Feedback,name="Feedback"),

    path('Logout/',views.Logout,name="Logout"),


]