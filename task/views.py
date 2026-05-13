from django.shortcuts import render, redirect, get_object_or_404
from .models import Book

# ✅ decoratorni shu yerga yozamiz
def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return redirect('login')

        if not hasattr(request.user, 'role') or request.user.role != 'admin':
            return render(request, 'no_permission.html')

        return view_func(request, *args, **kwargs)
    return wrapper


def book_list(request):
    books = Book.objects.all()
    return render(request, 'task/book_list.html', {'books': books})


@admin_required
def book_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        author = request.POST.get('author')

        if title and author:
            Book.objects.create(title=title, author=author)

        return redirect('book_list')

    return render(request, 'task/book_form.html')


@admin_required
def book_update(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.title = request.POST.get('title')
        book.author = request.POST.get('author')
        book.save()
        return redirect('book_list')

    return render(request, 'task/book_form.html', {'book': book})


@admin_required
def book_delete(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        return redirect('book_list')

    return render(request, 'task/book_delete.html', {'book': book})
