from django.shortcuts import render, redirect
from django.core.files.storage import FileSystemStorage
from BookApp.models import Category
from BookApp.models import BookDb
from django.utils.datastructures import MultiValueDictKeyError
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login
import datetime
from webapp.models import ContactDb
from django.contrib import messages
# Create your views here.
def index_page(request):
    books = BookDb.objects.count()
    category = Category.objects.count()
    date =datetime.datetime.now()
    return render(request, 'index.html',{'book_count': books,'category_count': category,'date':date})

def login_page(request):
    return render(request, 'Admin_login.html')

def admin_login(request):
    if request.method == "POST":
        un = request.POST.get('username')
        pswd = request.POST.get('password')
        if User.objects.filter(username__contains=un).exists():
            data = authenticate(username=un, password=pswd)
            if data is not None:
                login(request, data)
                request.session['username']=un
                request.session['password']=pswd
                messages.success(request, "Login successful..!")
                return redirect(index_page)
            else:
                messages.error(request, "Invalid username or password.")
                return redirect(login_page)
        else:
            messages.error(request, "Invalid username or password.")
            return redirect(login_page)

    return render(request, 'Admin_login.html')

def admin_logout(request) :
    del request. session['username' ]
    del request.session['password' ]
    return redirect(login_page)


def add_category(request):
    return render(request, 'Add_Category.html')


def save_category(request):
    if request.method == "POST":
        Category.objects.create(
            category_name=request.POST.get('category_name'),
            description=request.POST.get('description'),
            cover_image=request.FILES.get('cover_image')

        ),
        messages.success(request, "Category saved successfully..!")

    return redirect('add_category')


def view_category(request):
    data = Category.objects.all()
    return render(request, "View_Category.html", {'data': data})


def edit_category(request, category_id):
    category = Category.objects.get(id=category_id)
    return render(request, "Edit_Category.html", {'category': category})


def update_category(request, category_id):
    if request.method == "POST":
        category = Category.objects.get(id=category_id)
        category.category_name = request.POST.get('category_name')
        category.description = request.POST.get('description')

        if request.FILES.get('cover_image'):
            category.cover_image = request.FILES.get('cover_image')

        category.save()
        messages.success(request, "Category updated successfully..!")
    return redirect('view_category')


def delete_category(request, category_id):
    Category.objects.filter(id=category_id).delete()
    messages.success(request, "Category deleted successfully..!")
    return redirect('view_category')



def add_book(request):
    categories = Category.objects.all()
    return render(request, 'Add_Book.html',{'categories' :categories})


def save_book(request):
    if request.method == "POST":
        BookDb.objects.create(
            title=request.POST.get('title'),
            author=request.POST.get('author'),
            category=request.POST.get('category'),
            price=request.POST.get('price'),
            publisher=request.POST.get('publisher'),
            description=request.POST.get('description'),
            book_images=request.FILES.get('book_images')
        )
        messages.success(request, "Book added successfully..!")
    return redirect('view_books')


def view_books(request):
    data = BookDb.objects.all()
    return render(request, "View_Books.html", {'data': data})


def edit_book(request, book_id):
    book = BookDb.objects.get(id=book_id)
    categories = Category.objects.all()
    return render(request, "Edit_Book.html", {'book': book,'categories':categories})


def update_book(request, book_id):
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        category = request.POST.get('category')
        price = request.POST.get('price')
        publisher = request.POST.get('publisher')
        description = request.POST.get('description')

        try:
            img = request.FILES['book_images']
            fs = FileSystemStorage()
            file = fs.save(img.name, img)
        except MultiValueDictKeyError:
            file = BookDb.objects.get(id=book_id).book_images

        BookDb.objects.filter(id=book_id).update(
            title=title,
            author=author,
            category=category,
            price=price,
            publisher=publisher,
            description=description,
            book_images=file
        )
        messages.success(request, "Book updated successfully..!")
    return redirect('view_books')



def delete_book(request, book_id):
    BookDb.objects.filter(id=book_id).delete()
    messages.success(request, "Book deleted successfully..!")
    return redirect('view_books')


def view_messages(request):
    data = ContactDb.objects.all()
    # messages.success(request, "Message deleted successfully..!")
    return render(request, "View_Messages.html",{'data' : data})

def go_to_customer_home(request):
    return redirect('home_page')