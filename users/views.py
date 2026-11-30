from django.contrib import messages
from django.shortcuts import redirect, render, HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User, Group
from users.forms import UserCreationForm, customRegistrationForm, LoginForm, AssignRoleForm, CreateGroupForm
from django.contrib import messages
from django.contrib.auth.tokens import default_token_generator



# Create your views here.

def sign_up(request):
    
    # if request.method == 'GET':
    # form = UserCreationForm()
    form = customRegistrationForm()
    if request.method == 'POST':
        # form = UserCreationForm(request.POST)
        form = customRegistrationForm(request.POST)
        if form.is_valid():
            # print(form.cleaned_data)
            user = form.save(commit=False)  # Create a user object but don't save it to the database yet
            print(f"User object created: {user}")  # Debugging line
            user.set_password(form.cleaned_data['password1'])  # Set the password using the cleaned data
            print(form.cleaned_data)
            user.is_active = False  # Deactivate account until it is confirmed
            user.save()  # Save the user object to the database
            
            #registration successfull message
            messages.success(request, 'A confirmation email has been sent to your email address. Please confirm your email to complete the registration.')
            
            return redirect('sign_in')  # Redirect to the sign-in page after successful registration
            # username = form.cleanned_data['username']
            # password = form.cleaned_data['password1']
            # confirm_password = form.cleaned_data['password2']
        #     username = form.cleaned_data.get('username')
        #     password = form.cleaned_data.get('password1')
        #     confirm_password = form.cleaned_data.get('password2')
        #     if password == confirm_password:
        #         User.objects.create_user(username=username, password=password)
                
        #     else:
        #         # Handle the case where passwords do not match
        #         form.add_error('password2', 'Passwords do not match.')
        else:
            # Handle the case where the form is not valid
            print(f"{form.errors} Form is not valid.")  # Print form errors to the console for debugging
            
            
    return render(request, 'registered/signup.html', {'form': form})





def activate_user(request, uid, token):
    
    try:
        user = User.objects.filter(id=uid).first()
        if default_token_generator.check_token(user, token):
            user.is_active = True
            user.save()
            messages.success(request, 'Your account has been activated successfully. You can now log in.')
            return redirect('sign_in')
        else:
            return HttpResponse('Invalid activation link.')
        
    except User.DoesNotExist:
        return HttpResponse('User not found.')







def signin(request):
    
    # form = AuthenticationForm()
    form = LoginForm()
    
    if request.method == 'POST':
        # username = request.POST.get('username')
        # password = request.POST.get('password')
        
        # # print(f"Username: {username}, Password: {password}")  # Debugging line
        
        # user = authenticate(request, username=username, password=password)
        
        form = LoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')  # Redirect to a success page.
        
        
        # if user is not None:
        #     login(request, user)
        #     # messages.success(request, 'Login successful.')
        #     return redirect('home')  # Redirect to a success page.
        
    
    return render(request, 'registered/signin.html', {'form': form})


def sign_out(request):
    if request.method == 'POST':
        logout(request)
        # return redirect('sign_in')
        return redirect('home')
    return redirect('home')
    



def admin_dashboard(request):
    user = User.objects.all()
    return render(request, 'admin/dashboard.html', {'users': user})



def assign_role(request, user_id):
    user = User.objects.get(id=user_id)
    form = AssignRoleForm()
    if request.method == 'POST':
        form = AssignRoleForm(request.POST)
        if form.is_valid():
            role = form.cleaned_data['role']
            user.groups.clear()  # Clear existing roles
            user.groups.add(role)  # Assign new role
            messages.success(request, f'Role "{role}" assigned to user "{user.username}".')
            return redirect('admin_dashboard')
        
        
    return render(request, 'admin/assign_role.html', {'form': form, 'user': user})



def create_group(request):
    form = CreateGroupForm()
    if request.method == 'POST':
        form = CreateGroupForm(request.POST)
        if form.is_valid():
            group = form.save()
            messages.success(request, f'Group "{group.name}" created successfully.')
            return redirect('admin_dashboard')
    return render(request, 'admin/create_group.html', {'form': form})




def group_list(request):
    groups = Group.objects.all()
    return render(request, 'admin/group_list.html', {'groups': groups})