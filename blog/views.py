from django.shortcuts import render, get_object_or_404, redirect
from .models import Post
from .forms import CommentForm

import markdown
# Create your views here.

def index(request):
    latest_post_list = Post.objects.order_by('-created_at')[:5]
    context = {'latest_post_list':latest_post_list}
    return render(request,'blog/index.html',context)



def detail(request,post_id):
    post = get_object_or_404(Post,pk=post_id)

    post.content = markdown.markdown(post.content,extensions=[
        'markdown.extensions.extra',
        'markdown.extensions.codehilite',
        'markdown.extensions.toc',
    ])

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit = False)
            comment.post = post
            comment.author = request.user
            comment.save()
            return redirect('blog:detail',post_id=post_id)
    else:
        form = CommentForm()

    context = {
        'post':post,
        'form':form,
    }


    return render(request,'blog/detail.html',context)