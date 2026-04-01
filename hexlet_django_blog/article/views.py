from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from django.views import View
from hexlet_django_blog.article.models import Article
from hexlet_django_blog.article.forms import ArticleForm
from django.contrib import messages

# Create your views here.
class IndexView(View):
    def get(self, request, *args, **kwargs):
        articles = Article.objects.all()[:15]
        return render(
            request,
            'articles/index.html',
            context={
                "articles": articles,
            }
        )

class ArticleDetailView(IndexView):
    def get(self, request, tags, article_id):
        return HttpResponse(f"Статья номер {article_id}. Тег {tags}")

class ArticleView(View):
    def get(self, request, *args, **kwargs):
        article = get_object_or_404(Article, id=kwargs['id'])
        return render(
            request,
            'articles/show.html',
            context={
                'article': article
            }
        )
#Параметр id, который определен в маршруте, 
# приходит в обработчик в kwargs. 
# Он представляет собой словарь. 
# Если параметров в маршруте больше одного, 
# то они передадутся в обработчик в том же порядке, 
# в котором они определены в маршруте

class ArticleFormCreateView(View):
    def get(self, request, *args, **kwargs):
        form = ArticleForm()
        return render(request, "articles/create.html", {"form": form})
    
    def post(self, request, *args, **kwargs):
        form = ArticleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статья успешно создана')
            return redirect('article')
        messages.error(request, 'Данные не прошли валидацию')
        return render(
            request,
            'articles/create.html',
            {'form': form}
        )

class ArticleFormEditView(View):
    def get(self, request, *args, **kwargs):
        article_id = kwargs.get("id")
        article = Article.objects.get(id=article_id)
        form = ArticleForm(instance=article)
        return render(
            request, "articles/update.html", {"form": form, "article_id": article_id}
        )
    
    def post(self, request, *args, **kwargs):
        article_id = kwargs.get("id")
        article = Article.objects.get(id=article_id)
        form = ArticleForm(request.POST, instance=article)
        if form.is_valid():
            form.save()
            messages.success(request, 'Статья успешно отредактирована')
            return redirect("article")

        messages.error(request, 'Данные не прошли валидацию')
        return render(
            request, "articles/update.html", {"form": form, "article_id": article_id}
        )
    

class ArticleFormDeleteView(View):
    def post(self, request, *args, **kwargs):
        article_id = kwargs.get("id")
        article = Article.objects.get(id=article_id)
        if article:
            article.delete()
        return redirect("article")