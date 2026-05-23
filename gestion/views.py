from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from .models import Book, Loan
from .forms import ReviewForm

def book_list(request):
    books = Book.objects.all()
    return render(request, 'book_list.html', {'books': books})

@login_required
def borrow_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST' and book.available:
        Loan.objects.create(user=request.user, book=book)
        book.available = False
        book.save()
    return redirect('book_list')

@login_required
def return_book(request, loan_id):
    loan = get_object_or_404(Loan, id=loan_id, user=request.user, return_date__isnull=True)
    if request.method == 'POST':
        loan.return_date = timezone.now().date()
        loan.save()
        
        book = loan.book
        book.available = True
        book.save()
    return redirect('loan_history')

@login_required
def loan_history(request):
    loans = Loan.objects.filter(user=request.user).order_by('-loan_date')
    return render(request, 'loan_history.html', {'loans': loans})

@login_required
def add_review(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    if request.method == 'POST':
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.book = book
            review.user = request.user
            review.save()
            return redirect('book_list')
    else:
        form = ReviewForm()
    return render(request, 'add_review.html', {'form': form, 'book': book})