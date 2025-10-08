from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class PostListView(ListView):
	model = Post
	template_name = 'posts/post_list.html'
	context_object_name = 'posts'

	def get_queryset(self):
		return Post.objects.order_by('-fecha')

class PostDetailView(DetailView):
	model = Post
	template_name = 'posts/post_detail.html'
	context_object_name = 'post'

class PostCreateView(LoginRequiredMixin, CreateView):
	model = Post
	form_class = PostForm
	template_name = 'posts/post_form.html'
	def get_success_url(self):
		return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

class PostUpdateView(LoginRequiredMixin, UpdateView):
	model = Post
	form_class = PostForm
	template_name = 'posts/post_form.html'
	success_url = reverse_lazy('post_list')

class PostDeleteView(LoginRequiredMixin, DeleteView):
	model = Post
	template_name = 'posts/post_confirm_delete.html'
	success_url = reverse_lazy('post_list')
from django.shortcuts import render

# Create your views here.
