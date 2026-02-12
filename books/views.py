from django.shortcuts import render

# Create your views here.
def book_list(request,response):
    books = Book.objects.all()
    return render(request,'books/booklist.html',{'books':books})
