from django.shortcuts import render, redirect
from BookApp.models import Category,BookDb
from webapp.models import RegistrationDb,ContactDb,CartDb,CheckoutDb
from django.contrib import messages
import razorpay

# Create your views here.
def home_page(request):
    category = Category.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    return render(request, 'Home.html', {'category': category,'cart_total': cart_total})


def about_page(request):
    category = Category.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    return render(request, 'About.html',{'category': category,'cart_total': cart_total})

def popular_books(request):
    books = BookDb.objects.all()
    category = Category.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    return render(request, 'Popular_Books.html', {'books': books,'category': category,'cart_total': cart_total})




def filtered_books(request, book_category):
    books = BookDb.objects.filter(category=book_category)
    category = Category.objects.filter(category_name=book_category)
    category_nav = Category.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()

    return render(request, 'Filtered_Books.html', {'books': books,'category': category,'category_nav': category_nav,'cart_total': cart_total})

def single_book(request, book_id):
    books = BookDb.objects.get(id=book_id)
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    return render(request, 'Single_Book.html',{'books':books,'cart_total': cart_total})
def user_signup(request) :
    return render(request, 'Sign_up.html')

def user_signin(request) :
    return render(request, 'Sign_in.html')


def save_registration(request):
    if request.method == "POST":
        name = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirmPassword")


        user = RegistrationDb(Name=name,Email=email,Password=password,Confirm_Password=confirm_password)

        if RegistrationDb.objects.filter(Name=name).exists():
            messages.warning(request, "User already exists ..! ")
            return redirect(user_signup)
        elif RegistrationDb.objects.filter(Email=email).exists():
            messages.warning(request, "Email Id already exists ..! ")
            return redirect(user_signup)
        else:
            user.save()
            return redirect(user_login)
    return redirect('user_registration')


def user_login(request) :
    if request.method == "POST":
        name = request.POST.get("username")
        password = request.POST.get("password")
        if RegistrationDb.objects.filter(Name=name,Password=password).exists():
            request.session['Name']=name
            request.session['Password'] = password
            return redirect(home_page)
        else:
            return redirect(user_signin)
    else:
        return redirect(user_signin)

def user_logout(request):
    del request.session['Name']
    del request.session['Password']
    return redirect(home_page)

def save_contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        contact = request.POST.get('contact')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        ContactDb.objects.create(
            Name=name,
            Contact=contact,
            Subject=subject,
            Message=message
        )
        messages.success(request, "Message submitted")
        return redirect('contact_us')

    return render(request, 'Contact_us.html')


def contact_us(request):
    category = Category.objects.all()
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()

    return render(request, 'Contact_us.html', {
        'category': category,
        'cart_total': cart_total
    })


def add_cart(request):
    category = Category.objects.all()
    uname = request.session.get('Name')

    cart_items = CartDb.objects.filter(Username=request.session.get('Name'))


    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()

    #count total
    sub_total = 0
    delivery_charge = 0
    total_amount = 0
    for i in cart_items:
        sub_total += i.TotalPrice
    if sub_total > 500:
        delivery_charge = 50
    else:
        delivery_charge = 100
    total_amount = sub_total + delivery_charge

    return render(request, 'Add_to_cart.html', {
        'cart_items': cart_items,
        'cart_total': cart_total,
        'subtotal': sub_total,
        'delivery_charge': delivery_charge,
        'total': total_amount,
        'category': category,
    })



def save_cart(request):
    if request.method == "POST":
        book_name = request.POST.get('bookname')
        qty = int(request.POST.get('quantity'))
        price = float(request.POST.get('price'))
        total = float(request.POST.get('total'))
        uname = request.session.get('Name')

        if not uname:
            messages.warning(request, "You must be logged in to add to cart.")
            return redirect('login')

        book = BookDb.objects.filter(title=book_name).first()
        img = book.book_images if book else None

        obj = CartDb(
            Username=uname,
            BookName=book_name,
            Quantity=qty,
            Price=price,
            TotalPrice=total,
            Book_Image=img
        )
        obj.save()
        messages.success(request, "Item added to cart ")
        return redirect('add_cart')

    return redirect('product_page')



def view_cart(request):
    uname = request.session.get('Name')

    if not uname:
        messages.warning(request, "You need to log in to view your cart.")
        return redirect('login')

    cart_items = CartDb.objects.filter(Username=request.session.get('Name'))



    total_cart_amount = sum(item.TotalPrice for item in cart_items)

    return render(request, 'Add_to_cart.html', {
        'cart_items': cart_items,
        'total_cart_amount': total_cart_amount
    })



def remove_cart_item(request, item_id):
    uname = request.session.get('Name')

    if not uname:
        messages.warning(request, "You must be logged in.")
        return redirect('login')

    try:
        item = CartDb.objects.get(id=item_id, Username=request.session.get('Name'))
        item.delete()
        messages.success(request, "Item removed from cart.")
    except CartDb.DoesNotExist:
        messages.error(request, "Item not found.")

    return redirect('add_cart')


def checkout(request):
    category = Category.objects.all()

    uname = request.session.get('Name')

    cart_items = CartDb.objects.filter(Username=uname)
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    # count total
    sub_total = 0
    delivery_charge = 0
    total_amount = 0
    for i in cart_items:
        sub_total += i.TotalPrice
    if sub_total > 500:
        delivery_charge = 50
    else:
        delivery_charge = 100
    total_amount = sub_total + delivery_charge

    return render(request, 'Checkout.html', {'cart_items': cart_items,'cart_total': cart_total,
                   'subtotal': sub_total,
                   'delivery_charge': delivery_charge,
                   'total': total_amount,'category': category})

def checkout_save(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        country = request.POST.get('country')
        address1 = request.POST.get('address1')
        address2 = request.POST.get('address2')
        city = request.POST.get('city')
        zipcode = request.POST.get('zipcode')
        phone = request.POST.get('phone')
        email = request.POST.get('email')

        CheckoutDb.objects.create(
            First_Name=first_name,
            Last_Name=last_name,
            Country=country,
            Address1=address1,
            Address2=address2,
            City=city,
            Zipcode=zipcode,
            Phone=phone,
            Email=email
        )

    return redirect('payment')


def payment(request):
    uname = request.session.get('Name')
    cart_items = CartDb.objects.filter(Username=uname)
    cart_total = 0
    uname = request.session.get('Name')
    if uname:
        cart_total = CartDb.objects.filter(Username=uname).count()
    # count total
    sub_total = 0
    delivery_charge = 0
    total_amount = 0
    for i in cart_items:
        sub_total += i.TotalPrice
    if sub_total > 500:
        delivery_charge = 50
    else:
        delivery_charge = 100
    total_amount = sub_total + delivery_charge

    customer = CartDb.objects.order_by('-id').first()
    # Get the amount of the specified customer
    payy = sum(i.TotalPrice for i in cart_items)
    amount = int(payy * 100)
    payy_str = str(amount)

    if request.method == "POST":
        order_currency = 'INR'
        client = razorpay.Client(auth=('rzp_test_0ib0jPwwZ7I1lT', 'VjHNO5zKeKxz8PYe7VnzwxMR'))
        payment = client.order.create({'amount':amount, 'currency': order_currency})
        messages.success(request, "Payment successfull!")
    return render(request, 'Payment.html', {'cart_items': cart_items,'cart_total': cart_total,'payy_str':payy_str,
                   'subtotal': sub_total,
                   'delivery_charge': delivery_charge,
                   'total': total_amount})
