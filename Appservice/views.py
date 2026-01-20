from django.contrib import messages, auth
from django.contrib.auth import logout, update_session_auth_hash, authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404

# Create your views here.


from Appservice.forms import ContactForm, EditProfileForm, BookingForm, FeedbackReviewForm
from Appservice.models import photo, Category, Feedback, Payment, Booking, ContactMessage


def base(request):
    return render(request,'base.html')

def home(request):
    return render(request,'home.html')

def about(request):
    return render(request,'about.html')

# def demo(request):
#     return render(request,'services/demo.html')

def showpic(request):
    category_name = request.GET.get('category')
    if category_name is None:
        photos=photo.objects.all()
    else:
        photos = photo.objects.filter(category__name=category_name)
    categories = Category.objects.all()

    context = {'categories':categories,'photos':photos}
    return render(request,'services/gallery.html',context)


def uploadfunction(request):
    categories = Category.objects.all()
    if request.method == 'POST':
        data=request.POST
        image=request.FILES.get('image')

        if data['category'] !='none':
            selected_category=Category.objects.get(id=data['category'])
        elif data['category_new'] != '':
            selected_category,created=Category.objects.get_or_create(name=data['Category_new'])
        else:
            selected_category=None
        photos= photo.objects.create(category=selected_category,description=data['description'],image=image)
        return redirect('pic')
    context = {'key': categories}
    return render(request,'services/upload.html',context)


def photofunction(request,pk):
    photos = photo.objects.get(id=pk)

    return render(request,'services/photo.html',{'key2':photos})

def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Thank you for contacting us! We will get back to you soon.")
            return redirect('contact')
    else:
        form = ContactForm()

    return render(request, 'contact.html', {'form': form})


def bookingpage(request):
    form =  BookingForm()
    dict2 = {'myform':form}
    if request.method == 'POST':
        form =  BookingForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your service booking has been successfully submitted!')
    return render(request,'services/booking.html',dict2)


def feedback_review_view(request):
    if request.method == 'POST':
        form = FeedbackReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you for your feedback!')
            return redirect('feedback')
    else:
        form = FeedbackReviewForm()

    reviews = Feedback.objects.all().order_by('-created_at')
    return render(request, 'feedback.html', {'form': form, 'reviews': reviews})

def page(request):
    return render(request,'page1.html')

def loginfun(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect('home')  # Redirect to the home page
        else:
            messages.info(request, 'Invalid username or password')
            return redirect('login')
    return render(request, 'user_login.html')


def registerfunction(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return redirect('sign')  # Redirect back to the registration page

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username is already taken")
            return redirect('sign')  # Redirect back to the registration page

        # Create the user
        user = User.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, "Account created successfully")
        return redirect('log')  # Redirect to the login page after successful registration
    return render(request, 'user_register.html')

def logout_view(request):
    logout(request)
    return render(request, 'user_logout.html')  # Render the logout template

def profile_view(request):
    if request.user.is_authenticated:
        user = request.user
    else:
        user = None  # Handle the case where there is no logged-in user

    context = {
        'user': user,
    }
    return render(request, 'user_profile.html', context)

def change_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)  # Important for keeping the user logged in
            messages.success(request, 'Your password was successfully updated!')
            return redirect('profile')  # Redirect to the profile page after successful password change
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(request.user)
    return render(request, 'change_password.html', {'form': form})

@login_required
def edit_profile(request):
    if request.method == 'POST':
        form = EditProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your profile has been updated successfully.')
            return redirect('profile')  # Redirect to the profile page after saving
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = EditProfileForm(instance=request.user)

    return render(request, 'user_editprofile.html', {'form': form})


def payment_view(request):
    return render(request, 'payment.html')

def process_payment(request):
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        amount = request.POST.get('amount')

        # Process card details only if payment method is CARD
        if payment_method == 'CARD':
            card_number = request.POST.get('card_number')
            expiry_date = request.POST.get('expiry_date')
            cvv = request.POST.get('cvv')
            # Handle card validation and processing here

        # Create a Payment object
        payment = Payment.objects.create(
            payment_method=payment_method,
            amount=amount,
        )
        payment.save()

        # Add a success message
        messages.success(request, 'Payment processed successfully!')

        return redirect('payment_success')  # Redirect to success page

    return render(request, 'payment.html')

def payment_success(request):
    return render(request, 'success.html')

def sample(request):
    return render(request,'worker/sample.html')


def worker_register(request):
    if request.method == 'POST':
        firstname = request.POST['fname']
        lastname = request.POST['lname']
        username = request.POST['uname']
        email = request.POST['email']
        password = request.POST['pass1']
        cpassword = request.POST['pass2']

        # Check if passwords match
        if password != cpassword:
            messages.error(request, "Passwords do not match!")
            return redirect('worker_register')

        # Check if username or email already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('worker_register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('worker_register')

        # Create the user
        user = User.objects.create_user(first_name=firstname, last_name=lastname, username=username, email=email,
                                        password=password)
        user.save()
        print("User created")
        messages.success(request, "User registered successfully!")
        return redirect("worker_login")
    else:
        return render(request, 'worker/register.html')

def worker_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # Authenticate the user
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "You have successfully logged in.")
            return redirect('dashboard')  # Redirect to the home page or dashboard after login
        else:
            messages.error(request, "Invalid username or password.")
            return redirect('worker_login')

    return render(request, 'worker/login.html')

# Worker dashboard view
# @login_required
def worker_dashboard(request):
    worker = request.user  # Assuming the worker is the logged-in user
    return render(request, 'worker/dashboard.html', {'worker_name': worker.username})

# View Worker Profile
@login_required
def view_worker_profile(request):
    worker = request.user  # assuming the worker is the logged-in user
    return render(request, 'worker/view_profile.html', {'worker': worker})

# Edit Worker Profile
@login_required
def edit_worker_profile(request):
    worker = request.user  # get the logged-in worker
    if request.method == 'POST':
        worker.first_name = request.POST['fname']
        worker.last_name = request.POST['lname']
        worker.email = request.POST['email']
        worker.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('view_worker_profile')
    return render(request, 'worker/edit_profile.html', {'worker': worker})


# Change Worker Password
@login_required
def change_worker_password(request):
    if request.method == 'POST':
        form = PasswordChangeForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            update_session_auth_hash(request, form.user)  # Keep the user logged in after password change
            messages.success(request, 'Your password was successfully updated!')
            return redirect('view_worker_profile')
        else:
            messages.error(request, 'Please correct the error below.')
    else:
        form = PasswordChangeForm(user=request.user)
    return render(request, 'worker/change_password.html', {'form': form})

def worker_logout(request):
    logout(request)  # Logs out the current user
    messages.success(request, "You have successfully logged out.")
    return redirect('worker_login')  # Redirect to login page after logging out
    # return render(request, 'worker/logout.html')


def booking_list(request):
    bookings = Booking.objects.all()  # Fetch all loan objects from the database

    return render(request, 'worker/view_booking.html', {'bookings': bookings})

# Admin Registration View
def admin_register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']
        if password == confirm_password:
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already exists!")
                return redirect('admin_register')
            else:
                # Create Admin User
                user = User.objects.create_user(username=username, password=password, is_staff=True, is_superuser=True)
                user.save()
                messages.success(request, "Admin registered successfully!")
                return redirect('admin_login')
        else:
            messages.error(request, "Passwords do not match!")
            return redirect('admin_register')
    return render(request, 'admin/admin_register.html')

# Admin Login View
def admin_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "Username and password are required.")
            return redirect('admin_login')

        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff and user.is_superuser:
            login(request, user)
            messages.success(request, "Logged in successfully!")
            return redirect('admin_dashboard')
        else:
            messages.error(request, "Invalid credentials or not an admin!")
            return redirect('admin_login')

    return render(request, 'admin/login.html')


# Admin Dashboard
def admin_dashboard(request):
    return render(request, 'admin/admin_dashboard.html')


# Manage Users
def manage_users(request):
    users = User.objects.filter(is_staff=False)
    return render(request, 'admin/manage_users.html', {'users': users})


def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.username = request.POST['username']
        user.email = request.POST['email']
        user.first_name = request.POST['first_name']
        user.last_name = request.POST['last_name']

        # Update password if provided
        new_password = request.POST.get('password')
        if new_password:
            user.set_password(new_password)

        user.save()
        messages.success(request, "User updated successfully!")
        return redirect('manage_users')

    return render(request, 'admin/edit_user.html', {'user': user})


def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.delete()
        messages.success(request, "User deleted successfully!")
        return redirect('manage_users')

    return render(request, 'admin/delete_user.html', {'user': user})

def show_feedback(request):
    feedback_list = Feedback.objects.all()
    return render(request, 'admin/view_feedback.html', {'feedback_list': feedback_list})

def show_contact_messages(request):
    contact_messages = ContactMessage.objects.all()
    return render(request, 'admin/show_contact.html', {'contact_messages': contact_messages})


# Manage workers
def manage_workers(request):
    workers = User.objects.filter(is_staff=False)
    return render(request, 'admin/manage_worker.html', {'workers': workers})

# def edit_worker(request, worker_id):
#     worker = get_object_or_404(Worker, id=worker_id)
#     if request.method == 'POST':
#         worker.username = request.POST['username']
#         worker.email = request.POST['email']
#         worker.first_name = request.POST.get('first_name', '')
#         worker.last_name = request.POST.get('last_name', '')
#         worker.save()
#         return redirect('manage_workers')
#     return render(request, 'admin/edit_worker.html', {'worker': worker})