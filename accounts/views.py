from django.shortcuts import render, redirect
from .forms import SignUpForm

def signup(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])  # hashes password
            user.save()
            return redirect('login')  # redirect after success
    else:
        form = SignUpForm()
    return render(request, 'accounts/signup.html', {'form': form})