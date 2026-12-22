
from django.http import HttpResponse
from django.shortcuts import render
from .models import User
from .models import Restaurant
# Create your views here.
def say_hello(request):
    #return HttpResponse('Hello Django!')
    return render(request, 'home.html')

def open_signup(request):
    return render(request, 'signup.html')

def open_signin(request):
    return render(request, 'signin.html')

def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(email=email).exists():
            return HttpResponse("Email already exists. Please use a different email.")

        user = User(username=username, phone=phone, address=address, email=email, password=password)
        user.save()

        return render(request, 'signin.html')

        #return HttpResponse("Signup Successfull.")
        #return HttpResponse("SignUp Successfull data saved")
    

    else:
        return HttpResponse("Invalid request method.")


def signin(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        try:
            user = User.objects.get(username=username, password=password)
            if username == 'admin':
                return render(request, 'admin.html')
            else:
                return render(request, 'customer.html')


            #return HttpResponse("SignIn Successful.")

        except User.DoesNotExist:
            return render(request, 'failed.html')

def open_add_restaurant(request):
    return render(request, 'add_restaurant.html')

def add_restaurant(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        picture = request.POST.get('picture')
        cuisine = request.POST.get('cuisine')
        rating = request.POST.get('rating')
        
        try:
            Restaurant.objects.get(name = name)
            return HttpResponse("Duplicate restaurant!")
            
        except:
            Restaurant.objects.create(
                name = name,
                picture = picture,
                cuisine = cuisine,
                rating = rating,
            )
        return HttpResponse("Successfully Added !")
        #return render(request, 'admin_home.html')

        

        # Perform any necessary validation or processing here

        # For demonstration purposes, let's just print the values
        #print(f"Username: {username}")
        #print(f"Phone: {phone}")
        #print(f"Address: {address}")
        #print(f"Email: {email}")
        #print(f"Password: {password}")

        # Redirect to a success page or render a template
        