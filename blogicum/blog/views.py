from django.shortcuts import render, get_object_or_404, redirect
from django.utils import timezone
from .models import Post, Category,Congratulation
from django.views.generic import ListView, UpdateView,DetailView, DeleteView, CreateView
from .forms import CongratulationForm, ProfileEditForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.contrib.auth import get_user_model

User = get_user_model()


POSTS_PER_PAGE = 10


def page_not_found(request, exception):
    return render(request, 'pages/404.html', status=404)


def server_error(request):
    return render(request, 'pages/500.html', status=500)


def csrf_failure(request, reason=''):
    return render(request,'pages/403csrf.html')


def get_published_posts():
    return Post.objects.select_related(
        'author',
        'location',
        'category',
    ).filter(
        is_published=True,
        category__is_published=True,
        pub_date__lte=timezone.now(),
    )




class PostMixin:
    model = Post
    template_name = 'blog/create.html'
    fields = ['title', 'text', 'pub_date', 'location', 'category', 'image']

    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)



class PostCreateView(PostMixin,CreateView, LoginRequiredMixin):
    pass


class PostListView(ListView):
    model = Post
    ordering = '-pub_date'
    paginate_by = POSTS_PER_PAGE
    template_name = 'blog/index.html'
    
    def get_queryset(self):
        return get_published_posts().order_by('-pub_date')


class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CongratulationForm()
        return context


class PostDeleteView(DeleteView, LoginRequiredMixin):
    model = Post
    template_name = 'blog/create.html'
    success_url = reverse_lazy('blog:index')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['form'] = CongratulationForm()
        context['congratulations'] = (
            self.object.congratulations.select_related('author')
        )
        return context
class PostUpdateView(PostMixin,UpdateView, LoginRequiredMixin):
    pass

def category_posts(request, category_slug):
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    return render(
        request,
        'blog/category.html',
        {
            'category': category,
            'post_list': get_published_posts().filter(category=category),
        },
    )

@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    form = CongratulationForm(request.POST)
    if form.is_valid():
        congratulation = form.save(commit=False)
        congratulation.author = request.user
        congratulation.post = post
        congratulation.save()

    return redirect('blog:post_detail', pk=pk)


@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = ProfileEditForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect('blog:profile', username=request.user.username)
    else:
        form = ProfileEditForm(instance=request.user)

    return render(request, 'blog/edit_profile.html', {'form': form})


def profile(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = profile_user.posts.select_related(
        'author', 'category', 'location'
    ).order_by('-pub_date')

    paginator = Paginator(posts, POSTS_PER_PAGE)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'blog/profile.html', {
        'profile': profile_user,
        'page_obj': page_obj,
    })