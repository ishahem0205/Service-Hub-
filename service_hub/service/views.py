import django
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.hashers import check_password
from django.contrib import messages
from .models import *


# Create your views here.
@login_required
def homePage(request):
    return render(request, 'home.html')

def signupPage(request):
    if request.method=="POST":
        fullname=request.POST.get('full_name')
        username=request.POST.get('username')
        email=request.POST.get('email')
        psw=request.POST.get('psw')
        psw_repeat=request.POST.get('psw_repeat')
        user_types=request.POST.get('user_types')

        user_exist=CustomUser.objects.filter(username=username).exists()
        if user_exist:
            messages.warning(request, "Username ALready Exist")
            return redirect('signup')
        if psw==psw_repeat:
            CustomUser.objects.create_user(
                full_name=fullname,
                username=username,
                email=email,
                password=psw,
                user_types=user_types
            )
            messages.success(request, 'Account created')
            return redirect('login')
        messages.warning(request, "Password Didnot Match")
        return redirect('signup')
    return render(request, 'auth/signup.html')

def loginPage(request):
    if request.method=="POST":
        username=request.POST.get('username')
        psw=request.POST.get('psw')

        user= authenticate(request, username=username, password=psw)
        if user:
            login(request, user)
            messages.success(request, "Successfully Login")
            return redirect('home')
        else:
            messages.warning(request, "Invalid Credentials")
            return redirect('login')
    return render(request, 'auth/login.html')

def logoutPage(request):
    logout(request)
    messages.success(request,"Account Logout")
    return redirect('login')
@login_required
def changepassword(request):
    current_user=request.user
    if request.method=="POST":
        old_psw=request.POST.get('old_psw')
        psw=request.POST.get('psw')
        psw_repeat=request.POST.get('psw_repeat')

        if check_password(old_psw, current_user.password):
            if psw==psw_repeat:
                current_user.set_password(psw)
                current_user.save()
                update_session_auth_hash(request, current_user)
                messages.success(request,"Password hasbeen Changed")
                return redirect('home')
            messages.warning(request,"Password Didnt Match")
            return redirect("changepass")
        messages.warning(request,"Invalid Current Password")
        return redirect('changepass')
    return render(request, 'auth/changepasword.html')


#crud

# def categoryPage(request):
#     if request.user.user_types != "admin":
#         return HttpResponseForbidden("You are not allowed here")

#     data = Category.objects.all()
#     return render(request, "category/category.html", {'data': data})
@login_required
def categoryPage(request):
    data=Category.objects.all()
    return render(request, "category/category.html",{'data':data})

@login_required
def addcategoryPage(request):
    if request.method=="POST":
        name=request.POST.get('name')
        description=request.POST.get('description')
        Category.objects.create(
            name=name,
            description=description
        )
        messages.success(request,"Successfully Add Data")
        return redirect('cate')
    return render (request, "category/addcategory.html")
@login_required
def editcategoryPage(request, id):
    data=Category.objects.get(id=id)
    if request.method=="POST":
        data.name=request.POST.get('name')
        data.description=request.POST.get('description')
        data.save()
        messages.success(request,"Succesfully Update data")
        return redirect('cate')
    return render(request, "category/editcategory.html",{'data':data})
@login_required
def deletecategoryPage(request, id):
    Category.objects.get(id=id).delete()
    return redirect('cate')

def viewcategoryPage(request, id):
    data=Category.objects.get(id=id)
    return render(request, "category/viewcategory.html",{'data':data})


#service crud 
@login_required
def servicePage(request):
    cate = Category.objects.all()           #if request method GET na dileo hoy
    cate_get = request.GET.get('category')
    title_get = request.GET.get('title', '')  #search bar e titile None na ashe tai , "" disi
 
    data = Service.objects.all()
    if title_get:
        data = Service.objects.filter(title__icontains=title_get)
    if cate_get:
        data = Service.objects.filter(category_id=cate_get)
    
    context={
        'data': data,
        'cate': cate,
        'cate_get': cate_get,
        'title_get': title_get   #eta use korbo search bar e title show korar jonno
    }
    return render(request, "service/service.html", context)

@login_required
def addservicePage(request):
    Cate_data=Category.objects.all()

    if request.method=="POST":

        title=request.POST.get('title')
        description=request.POST.get('description')
        image=request.FILES.get('image')
        status=request.POST.get('status')
        category_id=request.POST.get('category')
        user=request.user
        category=Category.objects.get(id=category_id)

        Service.objects.create(
            title=title,
            description=description,
            image=image,
            status=status,
            user=user,
            category=category,
        )
        return redirect('service')
    return render (request, 'service/addservice.html', {'data':Cate_data})
@login_required
def editservicePage(request, id):
    data=Service.objects.get(id=id)
    Cate=Category.objects.all()
    if request.method=="POST":
    
        title=request.POST.get('title')
        description=request.POST.get('description')
        image=request.FILES.get('image')
        status=request.POST.get('status')
        category_id=request.POST.get('category')
      
        category=Category.objects.get(id=category_id)

    
        data.title=title
        data.description=description
        if image:
            data.image=image
        data.status=status
        data.category=category
        data.save()
        return redirect('service')

    return render (request, 'service/editservice.html', {'data':data , 'Cate':Cate})
@login_required
def deleteservicePage(request, id):
    Service.objects.get(id=id).delete()
    return redirect('service')
@login_required
def viewservicePage(request, id):
    data=Service.objects.get(id=id)
    return render(request, 'service/viewservice.html', {'data':data})
@login_required
def statuschangePage(request, id):
    data=Service.objects.get(id=id)
    if request.user.user_types != "admin" and request.user != data.user:    #eta dile extra security ashe nahole status change er id url e diye change kore felbe
        return HttpResponseForbidden()
    if data.status =="pending":
        data.status="inprogress"
    else:
        data.status="complete"
    data.save()
    return redirect('service')
        
#application crud
@login_required
def applyPage(request):
    data=Application.objects.all()
    return render(request, 'application/apply.html', {'data':data}) 
@login_required
def addapplyPage(request, id):
    post_by=Service.objects.get(id=id)
    if request.method=="POST":
        message=request.POST.get('messages')
        resume=request.FILES.get('resume')
        provider=request.user
       
        Application.objects.create(
            provider=provider,
            post=post_by,
            message=message,
            resume=resume
        )
        messages.success(request, "Successfully Applied")
        return redirect('service')  #jate appply korar por service page e chole jay
    return render(request, 'application/addapply.html', {'data':post_by})
@login_required
def editapplyPage(request, id):
    data=Application.objects.get(id=id)
    if request.method=="POST":
        messages=request.POST.get('messages')
        resume=request.FILES.get('resume')
        data.message=messages
        if resume:
            data.resume=resume
        data.save()
        return redirect('apply')
    return render(request, 'application/editapply.html', {'data':data})
@login_required
def deleteapplyPage(request, id):
    Application.objects.get(id=id).delete()
    return redirect('apply')    

    # create profile and its view 
@login_required
def profilePage(request):
    
    user = request.user

    profile = Profile.objects.filter(user=user).first()
    # services created by this user
    my_services = Service.objects.filter(user=user)
    # applications submitted by this user
    my_applications = Application.objects.filter(provider=user)

    received_applications=Application.objects.filter(post__user=user)

    context = {
        'profile': profile,
        'my_services': my_services,
        'my_applications': my_applications,
        'received_applications':received_applications
    }

    return render(request, 'profile/profile.html', context)
@login_required
def addprofilePage(request):
    if request.method=="POST":
        bio=request.POST.get('bio')
        image=request.FILES.get('image')
        current_user=request.user
        Profile.objects.create(
            user=current_user,
            bio=bio,
            profile_pic=image
        )
        return redirect('profile')
    return render(request, 'profile/addprofile.html')
@login_required
def editprofilePage(request, id):
    data=Profile.objects.get(id=id)
    if request.method=="POST":
        bio=request.POST.get('bio')
        image=request.FILES.get('image')
        data.bio=bio
        if image:
            data.profile_pic=image
        data.save()
        return redirect('profile')
    return render(request, 'profile/editprofile.html', {'data':data})

@login_required
def deleteprofilePage(request, id):
    Profile.objects.get(id=id).delete()
    return redirect('profile')

@login_required
def viewprofilePage(request):
    profile=Service.objects.filter(user=request.user)
    application=Application.objects.filter(provider=request.user)
    return render(request, 'viewprofile.html', {'profile':profile, 'application':application})