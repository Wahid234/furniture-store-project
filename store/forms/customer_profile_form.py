# # store/forms/customer_profile_form.py

# from django import forms
# from store.models import CustomerProfile
# from django.contrib.auth.models import User


# class CustomerProfileForm(forms.ModelForm):
#     class Meta:
#         model = CustomerProfile
#         fields = ['full_name', 'phone_number', 'address']
#         widgets = {
#             'full_name': forms.TextInput(attrs={'class': 'form-control'}),
#             'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
#             'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
#         }

# class CustomerWithUserForm(forms.ModelForm):
#     # حقول جدول User
#     username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
#     email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))
#     password = forms.CharField(widget=forms.PasswordInput(attrs={'class': 'form-control'}))

#     class Meta:
#         model = CustomerProfile
#         fields = ['username', 'email','password', 'full_name', 'phone_number', 'address']
#         widgets = {
#             'full_name': forms.TextInput(attrs={'class': 'form-control'}),
#             'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
#             'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
#         }

#     def save(self, commit=True):
#         # حفظ المستخدم
#         user = User.objects.create_user(
#             username=self.cleaned_data['username'],
#             email=self.cleaned_data['email'],
#             password=self.cleaned_data['password']
#         )
#         profile = super().save(commit=False)
#         profile.user = user
#         if commit:
#             profile.save()
#         return profile
    
# class CustomerWithUserEditForm(forms.ModelForm):
#     # نسمح بتعديل بيانات المستخدم المرتبط
#     username = forms.CharField(max_length=150, widget=forms.TextInput(attrs={'class': 'form-control'}))
#     email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control'}))

#     class Meta:
#         model = CustomerProfile
#         fields = ['full_name', 'phone_number', 'address']
#         widgets = {
#             'full_name': forms.TextInput(attrs={'class': 'form-control'}),
#             'phone_number': forms.TextInput(attrs={'class': 'form-control'}),
#             'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
#         }

#     def __init__(self, *args, **kwargs):
#         # استخراج كائن المستخدم من kwargs
#         self.user_instance = kwargs.pop('user_instance', None)
#         super().__init__(*args, **kwargs)
#         if self.user_instance:
#             self.fields['username'].initial = self.user_instance.username
#             self.fields['email'].initial = self.user_instance.email
#         self.order_fields(['username', 'email', 'full_name', 'phone_number', 'address'])


#     def save(self, commit=True):
#         if self.user_instance:
#             self.user_instance.username = self.cleaned_data['username']
#             self.user_instance.email = self.cleaned_data['email']
#             self.user_instance.save()

#         profile = super().save(commit=False)
#         profile.user = self.user_instance
#         if commit:
#             profile.save()
#         return profile