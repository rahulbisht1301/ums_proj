from allauth.socialaccount.adapter import DefaultSocialAccountAdapter
from allauth.account.adapter import DefaultAccountAdapter
from django.shortcuts import redirect


class CustomSocialAccountAdapter(DefaultSocialAccountAdapter):
    """Custom adapter to handle social account signup"""
    
    def pre_social_login(self, request, sociallogin):
        """
        Invoked just after a user successfully authenticates via a social provider,
        but before the login is actually processed.
        """
        # If user exists with this email, connect the social account
        if sociallogin.is_existing:
            return
            
        # Check if user with email already exists
        email = sociallogin.account.extra_data.get('email')
        if email:
            from django.contrib.auth import get_user_model
            User = get_user_model()
            try:
                user = User.objects.get(email=email)
                sociallogin.connect(request, user)
            except User.DoesNotExist:
                pass
    
    def save_user(self, request, sociallogin, form=None):
        """
        Save a newly signed up social login user.
        """
        user = super().save_user(request, sociallogin, form)
        
        # Get extra data from social account
        extra_data = sociallogin.account.extra_data
        
        # Update user fields from Google data
        if extra_data:
            if 'name' in extra_data:
                parts = extra_data['name'].split(' ', 1)
                user.first_name = parts[0]
                if len(parts) > 1:
                    user.last_name = parts[1]
            elif 'given_name' in extra_data:
                user.first_name = extra_data.get('given_name', '')
                user.last_name = extra_data.get('family_name', '')
            
            user.save()
            
            # Save user to userinfo model for email purposes
            from users.models import userinfo
            email = extra_data.get('email', user.email)
            name = extra_data.get('name', f"{user.first_name} {user.last_name}".strip())
            
            # Create userinfo entry if it doesn't exist
            if email and not userinfo.objects.filter(email=email).exists():
                userinfo.objects.create(
                    name=name or 'Unknown',
                    email=email,
                    mobile_number='',  # Not available from Google
                    registration_number=f"GOOGLE-{user.id}",  # Generate a unique registration number
                )
        
        return user
    
    def get_login_redirect_url(self, request):
        """
        Return the URL to redirect to after a successful login.
        """
        return '/'
    
    def is_auto_signup_allowed(self, request, sociallogin):
        """
        Always allow auto signup for social accounts.
        """
        return True


class CustomAccountAdapter(DefaultAccountAdapter):
    """Custom adapter for regular account operations"""
    
    def save_user(self, request, user, form, commit=True):
        """
        Save a newly signed up user (email/password signup).
        """
        user = super().save_user(request, user, form, commit=commit)
        
        # Save user to userinfo model for email purposes
        from users.models import userinfo
        
        email = user.email
        name = f"{user.first_name} {user.last_name}".strip() or user.username or email.split('@')[0]
        
        # Create userinfo entry if it doesn't exist
        if email and not userinfo.objects.filter(email=email).exists():
            userinfo.objects.create(
                name=name,
                email=email,
                mobile_number='',
                registration_number=f"EMAIL-{user.id}",
            )
        
        return user
    
    def get_login_redirect_url(self, request):
        """
        Return the URL to redirect to after login.
        """
        return '/'
    
    def get_logout_redirect_url(self, request):
        """
        Return the URL to redirect to after logout.
        """
        return '/'
    
    def get_signup_redirect_url(self, request):
        """
        Return the URL to redirect to after signup.
        """
        return '/'
