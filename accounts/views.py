from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views import View
from django.views.generic import UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

class CustomLogoutView(LogoutView):
    next_page = 'login'

class HomeView(LoginRequiredMixin, View):
    def get(self, request):
        posts = Post.objects.select_related('user').all()
        form = PostForm()
        return render(request, 'accounts/home.html', {'posts': posts, 'form': form})

    def post(self, request):
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
        posts = Post.objects.select_related('user').all()
        return render(request, 'accounts/home.html', {'posts': posts, 'form': form})

class PostUpdateView(LoginRequiredMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'accounts/post_edit.html'
    success_url = reverse_lazy('home')

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)

class PostDeleteView(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'accounts/post_confirm_delete.html'
    success_url = reverse_lazy('home')

    def get_queryset(self):
        return self.model.objects.filter(user=self.request.user)
