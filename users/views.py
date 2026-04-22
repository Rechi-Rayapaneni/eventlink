from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm, ProfileForm
from .models import UserProfile


# ---------------------------
# REGISTER VIEW
# ---------------------------
from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import RegisterForm
from .models import UserProfile

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        # print raw POST for debugging
        print("DEBUG: request.POST ->", dict(request.POST))

        if form.is_valid():
            # Prefer explicit POST value for `role` (our template <select name="role">)
            selected_role = request.POST.get('role') or form.cleaned_data.get('role')
            print("DEBUG: selected_role ->", selected_role)

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            # Use update_or_create so duplicates won't break
            UserProfile.objects.update_or_create(
                user=user,
                defaults={'role': selected_role or 'ATTENDEE'}
            )

            login(request, user)
            return redirect('home')
        else:
            print("DEBUG: form.errors ->", form.errors)
    else:
        form = RegisterForm()

    return render(request, 'users/register.html', {'form': form})



# ---------------------------
# LOGIN VIEW
# ---------------------------
def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("home")
    else:
        form = AuthenticationForm()

    return render(request, "users/login.html", {"form": form})


# ---------------------------
# LOGOUT VIEW
# ---------------------------
def logout_view(request):
    logout(request)
    return redirect("home")


# ---------------------------
# PROFILE VIEW
# ---------------------------
@login_required
def profile_view(request):
    # SAFE PROFILE ACCESS
    profile = getattr(request.user, "profile", None) or getattr(request.user, "userprofile", None)

    if profile is None:
        profile = UserProfile.objects.create(user=request.user)

    if request.method == "POST":
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("profile")
    else:
        form = ProfileForm(instance=profile)

    return render(request, "users/profile.html", {
        "form": form,
        "profile": profile,
        "user_obj": request.user,
    })
