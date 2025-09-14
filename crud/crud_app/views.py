from django.core.paginator import Paginator, EmptyPage
from django.db.models import Q
from django.shortcuts import render
from django.template.context_processors import request
from django.views.generic import CreateView
from django.contrib.auth.models import User
from django.contrib import messages, auth
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


from .forms import AuthorForm,BookForm

# Create your views here.

from .models import Book
from django.shortcuts import redirect


# def createBook(request):
#     books = Book.objects.all()
#     if request.method == 'POST':
#
#         title=request.POST.get('title')
#         price=request.POST.get('price')
#
#
#         book=Book(title=title, price=price)
#
#         book.save()
#
#     return render(request, 'book.html',{'books': books})# to see the page including content

def showBooks(request):
    books = Book.objects.all()

    paginator = Paginator(books, 1)
    page_number = request.GET.get('page')

    try:
        page = paginator.get_page(page_number)

    except EmptyPage:
        page = paginator.page(page_number.num_pages)

    return render(request, 'showbooks.html', {'books': books,'page':page})# to view

def detailsBook(request, book_id):
    book = Book.objects.get(id=book_id)
    return render(request, 'detailsbook.html', {'book': book})

# def updateBook(request, book_id):
#     book = Book.objects.get(id=book_id)
#     if request.method == 'POST':
#         title=request.POST.get('title')
#         price=request.POST.get('price')
#
#         book.title=title
#         book.price=price
#
#         book.save()
#
#         return redirect('/')
#     return render(request, 'update.html', {'book': book})

def deleteBook(request, book_id):
    book = Book.objects.get(id=book_id)

    if request.method == 'POST':
        book.delete()
        return redirect('/')
    return render(request, 'delete.html', {'book': book})

def createBook(request):

    book = Book.objects.all()

    if request.method == 'POST':
        form=BookForm(request.POST,request.FILES)


        if form.is_valid():
            form.save()

            return redirect('/')

    else:
        form=BookForm()

    return render(request, 'book.html', {'form': form, 'books': book})

def Create_Author(request):
    if request.method == 'POST':
        form=AuthorForm(request.POST)

        if form.is_valid():
            form.save()

            return redirect('/')

    else:
        form=AuthorForm()

    return render(request, 'author.html', {'form': form})

def updateBook(request, book_id):
    book = Book.objects.get(id=book_id)
    if request.method == 'POST':


        form=BookForm(request.POST,request.FILES, instance=book)

        if form.is_valid():
            form.save()

            return redirect('/')
    else:
        form=BookForm(instance=book)

    return render(request, 'update.html', {'form': form})

def index(request):
    return render(request, 'base.html')

def Search_Book(request):

    query = None

    books=None

    if request.GET:
        query = request.GET.get('q')

        books=Book.objects.filter(Q(title__icontains=query))

    else:
        query=None
        books=[]

    context={'books':books,'query':query}

    return render(request, 'search.html', context)

def Register_user(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('password1')


        if not username:
            messages.error(request, "Username is required")
            return redirect('register')

        if password == cpassword:
            if User.objects.filter(username=username).exists():
                messages.info(request, 'Username already exists')
                return redirect('register')

            elif User.objects.filter(email=email).exists():
                messages.info(request, 'Email already exists')
                return redirect('register')

            else:
                user = User.objects.create_user(
                    username=username,
                    first_name=first_name or "",
                    last_name=last_name or "",
                    email=email,
                    password=password
                )
                user.save()
                return redirect('login')
        else:
            messages.info(request, 'Password does not match')
            return redirect('register')

    return render(request, 'register.html')


def loginUser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Username or password is incorrect')
            return redirect('login')

    return render(request, 'login.html')





def logOut(request):
    auth.logout(request)
    return redirect('login')

def HomePage(request):
    if not request.user.is_authenticated:

        return redirect('login')
    return render(request, 'home.html')












