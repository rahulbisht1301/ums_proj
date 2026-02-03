from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Post

@login_required
def post_list(request):
    posts = Post.objects.all().order_by('-created_at')
    
    # Filter by topic if provided
    topic = request.GET.get('topic')
    if topic:
        posts = posts.filter(topic=topic)
    
    # Search functionality
    search = request.GET.get('search')
    if search:
        posts = posts.filter(title__icontains=search)
    
    # Get all topics for the filter bar
    topics = Post.TOPIC_CHOICES
    
    return render(request, 'blog/post_list.html', {
        'posts': posts,
        'topics': topics,
        'current_topic': topic,
        'search_query': search,
    })

@login_required
def post_detail(request, id):
    post = get_object_or_404(Post, id=id)
    # Get related posts from same topic
    related_posts = Post.objects.filter(topic=post.topic).exclude(id=post.id)[:3]
    return render(request, 'blog/post_detail.html', {
        'post': post,
        'related_posts': related_posts,
    })