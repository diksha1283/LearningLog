from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib import messages
from django.db.models import Q

from .models import Topic, Entry, Profile
from .forms import TopicForm, EntryForm, ProfileForm


# HOME / DASHBOARD
@login_required
def dashboard(request):
    search = request.GET.get('search', '')

    topics = Topic.objects.filter(user=request.user)

    if search:
        topics = topics.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(entries__title__icontains=search) |
            Q(entries__content__icontains=search)
        ).distinct()

    context = {
        'topics': topics,
        'total_topics': Topic.objects.filter(user=request.user).count(),
        'total_entries': Entry.objects.filter(
            topic__user=request.user
        ).count(),
        'search': search,
    }

    return render(request, 'journal/dashboard.html', context)


# REGISTER
def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            Profile.objects.get_or_create(user=user)
            login(request, user)
            return redirect('journal:dashboard')
    else:
        form = UserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )


# LOGIN
def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('journal:dashboard')
    else:
        form = AuthenticationForm()

    return render(
        request,
        'journal/registration/login.html',
        {'form': form}
    )


# LOGOUT
@login_required
def logout_view(request):
    logout(request)
    return redirect('journal:login')


# PROFILE
@login_required
def profile(request):
    profile_obj, created = Profile.objects.get_or_create(
        user=request.user
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile_obj
        )

        if form.is_valid():
            form.save()

            request.user.first_name = request.POST.get(
                'first_name', ''
            )
            request.user.last_name = request.POST.get(
                'last_name', ''
            )
            request.user.email = request.POST.get(
                'email', ''
            )

            request.user.save()

            messages.success(
                request,
                'Profile updated successfully!'
            )

            return redirect('journal:profile')
    else:
        form = ProfileForm(instance=profile_obj)

    context = {
        'form': form,
        'profile': profile_obj,
    }

    return render(
        request,
        'journal/profile.html',
        context
    )


# ADD TOPIC
@login_required
def topic_add(request):
    if request.method == 'POST':
        form = TopicForm(request.POST)

        if form.is_valid():
            topic = form.save(commit=False)
            topic.user = request.user
            topic.save()

            return redirect('journal:dashboard')
    else:
        form = TopicForm()

    return render(
        request,
        'journal/topic_form.html',
        {'form': form}
    )


# TOPIC DETAIL
@login_required
def topic_detail(request, id):
    topic = get_object_or_404(
        Topic,
        id=id,
        user=request.user
    )

    entries = topic.entries.all().order_by('-created_at')

    return render(
        request,
        'journal/topic_detail.html',
        {
            'topic': topic,
            'entries': entries,
        }
    )


# EDIT TOPIC
@login_required
def topic_edit(request, id):
    topic = get_object_or_404(
        Topic,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = TopicForm(request.POST, instance=topic)

        if form.is_valid():
            form.save()
            return redirect('journal:topic_detail', id=topic.id)
    else:
        form = TopicForm(instance=topic)

    return render(
        request,
        'journal/topic_form.html',
        {'form': form, 'topic': topic}
    )


# DELETE TOPIC
@login_required
def topic_delete(request, id):
    topic = get_object_or_404(
        Topic,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        topic.delete()
        return redirect('journal:dashboard')

    return render(
        request,
        'journal/topic_confirm_delete.html',
        {'topic': topic}
    )


# ADD ENTRY
@login_required
def entry_add(request, id):
    topic = get_object_or_404(
        Topic,
        id=id,
        user=request.user
    )

    if request.method == 'POST':
        form = EntryForm(request.POST)

        if form.is_valid():
            entry = form.save(commit=False)
            entry.topic = topic
            entry.save()

            return redirect('journal:topic_detail', id=topic.id)
    else:
        form = EntryForm()

    return render(
        request,
        'journal/entry_form.html',
        {'form': form, 'topic': topic}
    )


# EDIT ENTRY
@login_required
def entry_edit(request, id):
    entry = get_object_or_404(
        Entry,
        id=id,
        topic__user=request.user
    )

    if request.method == 'POST':
        form = EntryForm(request.POST, instance=entry)

        if form.is_valid():
            form.save()
            return redirect(
                'journal:topic_detail',
                id=entry.topic.id
            )
    else:
        form = EntryForm(instance=entry)

    return render(
        request,
        'journal/entry_form.html',
        {'form': form, 'entry': entry}
    )


# DELETE ENTRY
@login_required
def entry_delete(request, id):
    entry = get_object_or_404(
        Entry,
        id=id,
        topic__user=request.user
    )

    topic_id = entry.topic.id

    if request.method == 'POST':
        entry.delete()
        return redirect(
            'journal:topic_detail',
            id=topic_id
        )

    return render(
        request,
        'journal/entry_confirm_delete.html',
        {'entry': entry}
    )