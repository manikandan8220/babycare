from django.shortcuts import render, redirect
from .models import Category, Product, Testimonial, FAQ
from .forms import RegisterForm

def home(request):
    context = {
        'categories': Category.objects.all(),
        'products': Product.objects.all(),
        'testimonials': Testimonial.objects.all(),
        'faqs': FAQ.objects.all()
    }
    return render(request, 'home.html', context)

def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


from django.shortcuts import render
from .models import Product
from .models import Girls
from .models import Boys
from .models import Soap
from .models import Stroller
from .models import Bottle
from .models import Offers
from .models import About
from .models import Contact
from .models import Product
from .models import Addtocard
from .models import Payment
from .models import success_view
from .models import Search_redirect


def products(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

def boys(request):
    boys = Boys.objects.all()  
    return render(request, 'boys.html', {'boys': boys})


def girls(request):
    girls = Girls.objects.all()  
    return render(request, 'girls.html', {'girls': girls})

def soap(request):
    soap = Soap.objects.all()  
    return render(request, 'soap.html', {'soap': soap})

def stroller(request):
    stroller = Stroller.objects.all()  
    return render(request, 'stroller.html', {'stroller': stroller})

def bottle(request):
    bottle = Bottle.objects.all()  
    return render(request, 'bottle.html', {'bottle': bottle})

def offers(request):
    offers = Offers.objects.all()  
    return render(request, 'offers.html', {'offers': offers})

def about(request):
    about = About.objects.all()  
    return render(request, 'about.html', {'about': about})

def contact(request):
    contact = Contact.objects.all()  
    return render(request, 'contact.html', {'contact': contact})

def product(request):
    product = Product.objects.all()  
    return render(request, 'product.html', {'product': product})

def addtocard(request):
    addtocard = Addtocard.objects.all()  
    return render(request, 'addtocard.html', {'addtocard': addtocard})

def payment(request):
    payment = Payment.objects.all()  
    return render(request, 'payment.html', {'payment': payment})

def success(request):
    success = Success.objects.all()  
    return render(request, 'success.html', {'success': success})

def search_redirect(request):
    query = request.GET.get('q', '').lower()
    route_map = {
        'soap': 'soap/',
        'pampers': 'pampers/',   
    }
    return redirect(route_map.get(query, '/not-found/'))



# payment
from django.views.decorators.csrf import csrf_exempt
@csrf_exempt
def payment_view(request):
    if request.method == 'POST':
        # Get form data
        data = {
            'first_name': request.POST.get('first_name'),
            'company': request.POST.get('company'),
            'street': request.POST.get('street'),
            'apartment': request.POST.get('apartment'),
            'city': request.POST.get('city'),
            'phone': request.POST.get('phone'),
            'email': request.POST.get('email'),
            'payment_method': request.POST.get('payment_method'),
            'subtotal': request.POST.get('subtotal'),
            'discount': request.POST.get('discount'),
            'total': request.POST.get('total'),
        }

        return redirect('success')  
    return render(request, 'payment.html')
def success_view(request):
    return render(request, 'success.html')



# views.py
# pampers
from django.shortcuts import render
def products_view(request):
    products = [
        {"title": "Diaper Pants", "price": 680, "mrp": 800, "image": "images/pic1.png"},
        {"title": "Super Cute's", "price": 450, "mrp": 500, "image": "images/pic2.png"},
        {"title": "Mee Premium", "price": 700, "mrp": 1040, "image": "images/pic3.png"},
        {"title": "Mee Diaper Pants", "price": 580, "mrp": 650, "image": "images/pic4.png"},
        {"title": "Mee Pampers", "price": 800, "mrp": 950, "image": "images/pic5.png"},
        {"title": "Diaper Combo", "price": 1300, "mrp": 1650, "image": "images/pic6.png"},
    ]
    return render(request, 'products.html', {"products": products})

# views.py
# boys
from django.shortcuts import render
def boys_products(request):
    products = [
        {
            "id": 1,
            "title": "Diaper Pants",
            "price": 680,
            "mrp": 800,
            "rating": 5,
            "image": "images/boy1.png"
        },
        {
            "id": 2,
            "title": "Super Cute's",
            "price": 450,
            "mrp": 500,
            "rating": 5,
            "image": "images/boy2.png"
        },
        {
            "id": 3,
            "title": "Mee Premium",
            "price": 700,
            "mrp": 1040,
            "rating": 5,
            "image": "images/boy3.png"
        },
        {
            "id": 4,
            "title": "Mee Diaper Pants",
            "price": 580,
            "mrp": 650,
            "rating": 5,
            "image": "images/boy4.png"
        },
        {
            "id": 5,
            "title": "Mee Pampers",
            "price": 800,
            "mrp": 950,
            "rating": 5,
            "image": "images/boy5.png"
        },
        {
            "id": 6,
            "title": "Diaper Combo",
            "price": 1300,
            "mrp": 1650,
            "rating": 5,
            "image": "images/boy6.png"
        },
    ]
    return render(request, 'boys.html', {'products': products})
# views.py
# girls
from django.shortcuts import render
def girls_view(request):
    products = [
        {
            'title': 'Diaper Pants',
            'image': 'images/pic7.png',
            'rating': 5,
            'mrp': 800,
            'price': 680,
        },
        {
            'title': 'Super Cute\'s',
            'image': 'images/pic8.png',
            'rating': 5,
            'mrp': 500,
            'price': 450,
        },
        {
            'title': 'Mee Premium',
            'image': 'images/pic9.png',
            'rating': 5,
            'mrp': 1040,
            'price': 700,
        },
        {
            'title': 'Mee Diaper Pants',
            'image': 'images/pic10.png',
            'rating': 5,
            'mrp': 650,
            'price': 580,
        },
        {
            'title': 'Mee Pampers',
            'image': 'images/pic11.png',
            'rating': 5,
            'mrp': 950,
            'price': 800,
        },
        {
            'title': 'Diaper Combo',
            'image': 'images/pic12.png',
            'rating': 5,
            'mrp': 1650,
            'price': 1300,
        },
    ]
    return render(request, 'girls.html', {'products': products})

# views.py
# soap
from django.shortcuts import render
def soap_list(request):
    products = [
        {
            "name": "Diaper Pants",
            "image": "images/soap1.png",
            "price": 680,
            "mrp": 800,
        },
        {
            "name": "Super Cute's",
            "image": "images/soap2.png",
            "price": 450,
            "mrp": 500,
        },
        {
            "name": "Mee Premium",
            "image": "images/soap3.png",
            "price": 700,
            "mrp": 1040,
        },
        {
            "name": "Mee Diaper Pants",
            "image": "images/soap4.png",
            "price": 580,
            "mrp": 650,
        },
        {
            "name": "Mee Pampers",
            "image": "images/soap5.png",
            "price": 800,
            "mrp": 950,
        },
        {
            "name": "Diaper Combo",
            "image": "images/soap6.png",
            "price": 1300,
            "mrp": 1650,
        },
    ]

    return render(request, 'soap.html', {'products': products})
# views.py
# stroller
def stroller_products(request):
    products = [
        {
            "name": "Diaper Pants",
            "image": "images/str1.png",
            "price": 680,
            "mrp": 800,
        },
        {
            "name": "Super Cute's",
            "image": "images/str2.png",
            "price": 450,
            "mrp": 500,
        },
        {
            "name": "Mee Premium",
            "image": "images/str3.png",
            "price": 700,
            "mrp": 1040,
        },
        {
            "name": "Mee Diaper Pants",
            "image": "images/str4.png",
            "price": 580,
            "mrp": 650,
        },
        {
            "name": "Mee Pampers",
            "image": "images/str5.png",
            "price": 800,
            "mrp": 950,
        },
        {
            "name": "Diaper Combo",
            "image": "images/str6.png",
            "price": 1300,
            "mrp": 1650,
        },
    ]
    return render(request, 'stroller.html', {'products': products})
# views.py
# bottle
from django.shortcuts import render
def bottle_view(request):
    products = [
        {
            'name': 'Diaper Pants (Large) - 52 pcs',
            'price': 680,
            'mrp': 800,
            'image': 'images/bot1.png'
        },
        {
            'name': 'Little Angel Baby Wipes (72 Wipes)',
            'price': 129,
            'mrp': 149,
            'image': 'images/bot2.png'
        },
        {
            'name': 'Feeding Bottle 250ml - Pink',
            'price': 249,
            'mrp': 299,
            'image': 'images/bot3.png'
        },
        {
            'name': 'R for Rabbit First Feed Bottle (Blue)',
            'price': 399,
            'mrp': 450,
            'image': 'images/bot4.png'
        },
        {
            'name': 'Mee Mee Premium Feeding Bottle (Green)',
            'price': 225,
            'mrp': 270,
            'image': 'images/bot5.png'
        },
        {
            'name': 'Pigeon Peristaltic Nursing Bottle',
            'price': 310,
            'mrp': 350,
            'image': 'images/bot6.png'
        },
    ]
    return render(request, 'bottle.html', {'products': products})
# views.py
# offer
from django.shortcuts import render

def offers_view(request):
    products = [
        {
            'name': "Diaper Pants",
            'price': 680,
            'mrp': 800,
            'image': 'images/pic2.png',
        },
        {
            'name': "Super Cute's",
            'price': 450,
            'mrp': 500,
            'image': 'images/boy2.png',
        },
        {
            'name': "Mee Premium",
            'price': 700,
            'mrp': 1040,
            'image': 'images/pic7.png',
        },
        {
            'name': "Mee Diaper Pants",
            'price': 580,
            'mrp': 650,
            'image': 'images/soap2.png',
        },
        {
            'name': "Mee Pampers",
            'price': 800,
            'mrp': 950,
            'image': 'images/str2.png',
        },
        {
            'name': "Diaper Combo",
            'price': 1300,
            'mrp': 1650,
            'image': 'images/bot4.png',
        },
    ]
    return render(request, 'offers.html', {'products': products})























































































from django.shortcuts import render
def home(request):
    # Category Cards
    categories = [
        {"title": "Diapers & Pampers", "img": "images/img2.png"},
        {"title": "Baby Dress", "img": "images/img3.png"},
        {"title": "Baby Soap", "img": "images/img4.png"},
        {"title": "Baby Stroller & Prams", "img": "images/img5.png"},
    ]

    # Trust Section
    trust_items = [
        {
            "img": "images/s1.png",
            "title": "Dermatologist Approved",
            "desc": "Every product is tested and safe for even the most sensitive baby skin."
        },
        {
            "img": "images/s2.png",
            "title": "Natural & Non-Toxic Ingredients",
            "desc": "We use only gentle, plant-based formulas free from harsh chemicals."
        },
        {
            "img": "images/s3.png",
            "title": "Loved by Thousands of Parents",
            "desc": "Real reviews, real results trusted by families across the country."
        },
        {
            "img": "images/s4.png",
            "title": "Eco-Friendly Promise",
            "desc": "From biodegradable packaging to cruelty-free manufacturing."
        },
        {
            "img": "images/s5.png",
            "title": "Fast & Reliable Shipping",
            "desc": "We deliver swiftly and safely because every moment counts."
        },
    ]

    # Best Sellers Section
    products = [
        {
            "name": "wipes",
            "image": "images/img6.png",
            "mrp": 1444,
            "price": 1299,
            "label": "NEW"
        },
        {
            "name": "Mama Miel Baby",
            "image": "images/img7.png",
            "mrp": 1444,
            "price": 1299,
            "label": "NEW"
        },
        {
            "name": "Zibuyu",
            "image": "images/img8.png",
            "mrp": 1444,
            "price": 1299,
            "label": "NEW"
        },
    ]

    # Trending Products Section
    trending_products = [
        {
            "title": "Baby Stroller",
            "description": "Explore the world in comfort with our smooth and stylish baby stroller. Designed for safety, ease, and flexibility — perfect for every little adventure. Lightweight, foldable, and parent-friendly for life on the go.",
            "image": "images/img9.png",
            "reverse": False,
        },
        {
            "title": "Feeding Bottle",
            "description": "The baby feeding bottle is made from 100% BPA-free, safe materials. Its soft silicone nipple feels natural and gentle on the baby's mouth. The anti-colic design reduces gas and fussiness. Lightweight, easy to hold, and perfect for daily use.",
            "image": "images/img10.png",
            "reverse": True,
        },
        {
            "title": "Pampers",
            "description": "Keep your baby dry, comfy, and smiling all day with our ultra-soft diapers. Designed with leak-lock tech and breathable layers. Gentle on delicate skin — perfect for day and night comfort.",
            "image": "images/img11.png",
            "reverse": False,
        }
    ]

    # Testimonials Section
    testimonials = [
        {
            "name": "Rahul S.",
            "location": "Bangalore, India",
            "img": "https://cdn-icons-png.flaticon.com/512/147/147144.png",
            "message": "We love the stroller – lightweight, easy to fold, and super smooth on roads. Perfect for city walks. The quality feels premium, and my daughter is always comfy in it."
        },
        {
            "name": "Priya M.",
            "location": "Chennai, India",
            "img": "https://cdn-icons-png.flaticon.com/512/194/194938.png",
            "message": "The EarthBubs diapers are amazing! My baby sleeps through the night without any leaks or rashes. I’ve tried many brands, but this one is truly gentle and reliable."
        },
        {
            "name": "Anika R.",
            "location": "Mumbai, India",
            "img": "https://cdn-icons-png.flaticon.com/512/4140/4140048.png",
            "message": "I ordered the baby soap kit and I’m blown away. The lotion and wash are so gentle, and the natural fragrance is lovely. No irritation at all – just soft, healthy skin."
        }
    ]

    faqs = [
        {
            "question": "Are your products safe for newborns?",
            "answer": "Yes, all our products are dermatological tested and made with gentle, non-toxic ingredients that are safe for newborns and sensitive skin."
        },
        {
            "question": "How long does delivery take?",
            "answer": "Delivery usually takes 3–7 business days depending on your location."
        },
        {
            "question": "Can I return or exchange a product?",
            "answer": "Yes, we offer a 14-day return and exchange policy for unused and unopened products."
        },
        {
            "question": "What payment methods do you accept?",
            "answer": "We accept credit/debit cards, UPI, net banking, and popular digital wallets."
        },
        {
            "question": "Are your skincare products organic or natural?",
            "answer": "Yes, our products are made from organic and natural ingredients with no harmful chemicals or artificial fragrances."
        },
    ]

    # Render all sections to the home.html template
    return render(request, 'home.html', {
        "categories": categories,
        "trust_items": trust_items,
        "products": products,
        "trending_products": trending_products,
        "testimonials": testimonials,
         "faqs": faqs
    })







