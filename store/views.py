from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import Product,User

def home(request):
    products = Product.objects.all()
    return render(request, 'index.html', {'products': products})

from django.shortcuts import render

def index(request):
    return render(request, 'index.html')
from django.shortcuts import render, redirect 
from django.contrib.auth import authenticate, login
from django.contrib import messages 

def user_login(request):
    if request.method == 'POST':
        username = request.POST['email']
        password = request.POST['password']

        user = authenticate(request, email=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')   # redirect after login
        else:
            messages.error(request, 'Invalid username or password')
    
    return render(request,'login.html')

def profile(request):
    email = request.session.get('email')

    if email is not None:
        try:
            user=User.objects.get(email=email)
            return render(request,'profile.html', {'user': user})
        except User.DoesNotExist:
            messages.error(request,"User not found.")
            return redirect('login')
    else:
            messages.warning(request, "You need to log in to access your profile")
            return redirect('login')
    
def editprofile(request):
     email=request.session.get('email')
     user=User.objects.get(email=email)
#Get the user object
     if request.method=='POST':
        #Get the form data
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        location =request.POST.get('location')
        user.name = name
        user.phone = phone
        User.address = location
        user.save()
        messages.success(request,'profile updated successfully!')
        return redirect('profile')
     return render (request,'profile.html',{'user':user})

def register(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        address = request.POST.get('address')
        phone = request.POST.get('phone')
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered.')
        else:
            User.objects.create(name=name, email=email, password=password, address=address, phone=phone)
            messages.success(request, 'Registration successful!')
            return redirect('index') 
    return render(request, 'register.html')

def login(request):
    if request.method =='POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user = User.objects.get(email=email, password=password)
            request.session['email'] =  user.email
            return redirect('home')
        except User.DoesNotExist:
            return render(request,'login.html',{'error': 'Invalid email or password.'})
    return render(request,'login.html')

from .models import Product

def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})

def addtocart(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.POST.get('image')

        product = {
            'name': name,
            'price': price,
            'image': image
        }

        # Create cart session if not exists

        if 'cart' not in request.session:
            request.session['cart'] = []

        cart = request.session['cart']

        cart.append(product)

        request.session['cart'] = cart

        messages.success(request, "Product Added To Cart")

        return redirect('cart')

    return redirect('products')


# Cart Page

def cart(request):

    cart_items = request.session.get('cart', [])

    total = 0

    for item in cart_items:
        total += int(item['price'])

    context = {
        'cart': cart_items,
        'total': total
    }

    return render(request, 'cart.html', context)


# Remove From Cart

def removefromcart(request, index):

    cart = request.session.get('cart', [])

    if request.method == 'POST':

        if index < len(cart):

            cart.pop(index)

            request.session['cart'] = cart

            messages.success(request, "Product Removed From Cart")

    return redirect('cart')

def wishlist(request):

    wishlist_items = request.session.get('wishlist', [])

    context = {
        'wishlist': wishlist_items
    }

    return render(request, 'wishlist.html', context)


# Add To Wishlist

def addtowishlist(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        price = request.POST.get('price')
        image = request.POST.get('image')

        product = {
            'name': name,
            'price': price,
            'image': image
        }

        # Create wishlist session if not exists

        if 'wishlist' not in request.session:
            request.session['wishlist'] = []

        wishlist = request.session['wishlist']

        wishlist.append(product)

        request.session['wishlist'] = wishlist

        messages.success(request, "Product Added To Wishlist")

        return redirect('wishlist')

    return redirect('products')


# Remove From Wishlist

def removefromwishlist(request, index):

    wishlist = request.session.get('wishlist', [])

    if request.method == 'POST':

        if index < len(wishlist):

            wishlist.pop(index)

            request.session['wishlist'] = wishlist

            messages.success(request, "Product Removed From Wishlist")

    return redirect('wishlist')

def feedback(request):

    if request.method == 'POST':

        name = request.POST.get('name')
        email = request.POST.get('email')
        rating = request.POST.get('rating')
        feedback_message = request.POST.get('feedback')

        # Print data in terminal

        print(name)
        print(email)
        print(rating)
        print(feedback_message)

        # Success Message

        messages.success(
            request,
            "Thank You For Your Feedback 🎮"
        )

        return redirect('feedback')

    return render(request, 'feedback.html')