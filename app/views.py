from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib import messages

from django.views.generic.edit import CreateView, UpdateView, DeleteView

from django.contrib.auth.decorators import login_required

from . models import Tasks_list

from django.urls import reverse_lazy

def home(request):
    return render(request, 'app/pages/home.html')



def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)

            next_url = request.GET.get('url')
            if next_url:
                return redirect(next_url)
            return redirect('home')
        
        messages.error(request, 'Incorrect Username or Password')
    return render(request, 'app/auth/user_login.html')



def user_register(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exits')
            return redirect('register')
        
        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already exist')
            return redirect('register')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password

        )

        login(request, user)
        return redirect('home')
    return render(request, 'app/auth/user_register.html')



def user_logout(request):
    logout(request)
    return redirect('home')




@login_required(login_url='login')
def task(request):

    tasks = Tasks_list.objects.filter(user=request.user)

    return render(request,'app/pages/tasks.html', {'tasks':tasks})

@login_required(login_url='login')
def toggle_task_status(request, task_id):
    task = get_object_or_404(Tasks_list, id=task_id, user=request.user)\
    
    task.is_completed = not task.is_completed
    task.save()

    return redirect('task')


class AddTaskView(CreateView):
    model = Tasks_list
    template_name = 'app/pages/add_task.html'
    success_url = reverse_lazy('task')

    fields = ['title', 'description', 'due_at']


    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    



class UpdateTaskView(UpdateView):
    model = Tasks_list
    template_name = 'app/pages/update_task.html'
    success_url = reverse_lazy('task')

    fields = ['title', 'description',  'due_at', 'is_completed']

    def get_queryset(self):
        return Tasks_list.objects.filter(user=self.request.user)
    
    def form_valid(self,form):
        if form.instance.is_completed:
            print(f"Task {form.instance.title} marked as completed!")
        return super().form_valid(form)

    





