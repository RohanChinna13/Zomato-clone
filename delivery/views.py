
from django.http import HttpResponse
from django.shortcuts import render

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

        #return HttpResponse("Signup Successfull.")
        return HttpResponse(f"<h3>Signup Successful!</h3><p><strong>Username:</strong> {username}</p><p><strong>Phone:</strong> {phone}</p><p><strong>Address:</strong> {address}</p><p><strong>Email:</strong> {email}</p><p><strong>Password:</strong> {password}</p>")
    

    else:
        return HttpResponse("Invalid request method.")

        # Perform any necessary validation or processing here

        # For demonstration purposes, let's just print the values
        #print(f"Username: {username}")
        #print(f"Phone: {phone}")
        #print(f"Address: {address}")
        #print(f"Email: {email}")
        #print(f"Password: {password}")

        # Redirect to a success page or render a template
        