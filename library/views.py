from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden 
from .models import User,Book,Borrow

# Create your views here.

def book_list(request):
    books = Book.objects.all()
    return render(request, 'library/book_list.html',{
        'books': books
    })


def read_more(request,pk):
    books = get_object_or_404(Book,pk=pk)
    return render(request,'library/full_info_book.html',{'book':books})


@login_required
def create_book(request):
    if not request.user.is_staff:
        return HttpResponseForbidden("You cannot add book")
    if request.method == 'POST':
        Book.objects.create(
            title = request.POST['title'],
            author = request.POST['author'],
            copies = request.POST['copies'],
            pages = request.POST['pages'],
            description = request.POST['description'],
            price = request.POST['price'],
            photo = request.FILES.get('photo'),
        )
        return redirect('book_list')
    return render(request, 'library/create_book.html')


@login_required
def update_book(request,pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You cannot updated")
    book = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        book.title = request.POST['title']
        book.author = request.POST['author']
        book.copies = request.POST['copies']
        book.pages = request.POST['pages']
        book.description = request.POST['description']
        book.price = request.POST['price']
        if request.FILES.get('photo'):
            book.photo = request.FILES.get('photo')
        book.save()
        return redirect('book_list')
    return render(request, 'library/update_book.html',{'book':book})


@login_required
def delete_book(request,pk):
    if not request.user.is_staff:
        return HttpResponseForbidden("You cannot deleted")
    book = get_object_or_404(Book,pk=pk)
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    return render(request, 'library/delete_book.html',{'book': book})




@login_required
def borrow_book(request,pk):
    book = get_object_or_404(Book,pk=pk)
    if book.copies > 0:
        book.copies -= 1
        book.save()
        Borrow.objects.create(
            user=request.user,
            book = book,
            returned = False
        )
        return redirect('book_list')
    else:
        return redirect('read_more', pk=book.pk)
    

@login_required
def my_books(request):
    borrowed_records = Borrow.objects.filter(user = request.user, returned = False)
    return render(request, 'library/my_books.html',{'borrowed_records': borrowed_records})



@login_required
def return_book(request,pk):
    borrow_record = get_object_or_404(Borrow, pk=pk, user = request.user)
    book = borrow_record.book
    book.copies +=1
    book.save()
    borrow_record.returned = True
    borrow_record.save()
    return redirect('my_books')