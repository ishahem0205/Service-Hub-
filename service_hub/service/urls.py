from django.urls import path
from .views import *
urlpatterns = [
    path('home/', homePage, name='home'),
    path('signup/', signupPage, name='signup'),
    path('', loginPage, name='login'),
    path('logout/', logoutPage, name='logout'),
    path('changepassword/', changepassword, name='changepass'),

    path('category/',categoryPage,name='cate'),
    path('addcategory/',addcategoryPage,name='addcate'),
    path('editcategory/<int:id>/',editcategoryPage,name='editcate'),
    path('deletecategory/<int:id>/',deletecategoryPage,name='deletecate'),
    path('viewcategory/<int:id>/',viewcategoryPage,name='viewcate'),

     path('service/',servicePage,name='service'),
     path('addservice/',addservicePage,name='addservice'),
     path('editservice/<int:id>/',editservicePage,name='editservice'),
     path('deleteservice/<int:id>/',deleteservicePage,name='deleteservice'),
     path('viewservice/<int:id>/',viewservicePage,name='viewservice'),
     path('statuschange/<int:id>/',statuschangePage,name='statuschange'),

     path('apply/',applyPage,name='apply'),
     path('addapply/<int:id>/',addapplyPage,name='addapply'),
     path('editapply/<int:id>/',editapplyPage,name='editapply'),
     path('deleteapply/<int:id>/',deleteapplyPage,name='deleteapply'),

     path('profile/',profilePage,name='profile'),
     path('addprofile/',addprofilePage,name='addprofile'),
     path('editprofile/<int:id>/',editprofilePage,name='editprofile'),
     path('deleteprofile/<int:id>/',deleteprofilePage,name='deleteprofile'),


     path('viewprofile/', viewprofilePage, name="view")
]
