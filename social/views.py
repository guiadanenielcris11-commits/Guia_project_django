from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Profile, Post


@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    posts = Post.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'social/profile.html',
        {
            'profile': profile,
            'posts': posts
        }
    )


@login_required
def update_profile(request):
    profile, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        if request.FILES.get('profile_picture'):
            profile.profile_picture = request.FILES['profile_picture']

        if request.FILES.get('cover_photo'):
            profile.cover_photo = request.FILES['cover_photo']

        profile.bio = request.POST.get('bio', '')
        profile.location = request.POST.get('location', '')

        profile.save()

        return redirect('profile')

    return render(
        request,
        'social/update_profile.html',
        {'profile': profile}
    )


@login_required
def create_post(request):
    if request.method == 'POST':
        content = request.POST.get('content', '')
        image = request.FILES.get('image')

        if content.strip() or image:
            Post.objects.create(
                user=request.user,
                content=content,
                image=image
            )

        return redirect('profile')

    return redirect('profile')