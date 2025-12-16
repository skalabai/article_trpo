from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse
from .models import Article


def article_list(request):
    articles = Article.objects.all().order_by('-created_at')
    return render(request, 'articles/list.html', {'articles': articles})


def article_create(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            Article.objects.create(title=title, content=content)
            return redirect('article_list')
    return render(request, 'articles/form.html')

def article_edit(request, id):
    article = get_object_or_404(Article, id=id)
    
    if request.method == 'POST':
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            article.title = title
            article.content = content
            article.save()
            return redirect('article_list')
    
    return render(request, 'articles/form.html', {'article': article})