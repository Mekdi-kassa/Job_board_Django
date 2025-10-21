from rest_framework import serializers
from django.contrib.auth.hashers import make_password ,check_password
import re ,os
from .models import UserRegistration , CompanyRegistration
from django.core.files.uploadedfile import UploadedFile
class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only = True,
        required = True,
        min_length = 8,
        style = {'input_type' :'password'},
        help_text="Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one number, and one special character.",
    )
    class Meta:
        model = UserRegistration
        fields = [
        'id', 'first_name', 'last_name', 'email', 'username', 
        'password', 'resume', 'about_you', 'picture', 
        'created_at', 'updated_at'
        ]
        read_only_fields = ['id','created_at', 'updated_at']
    def validate_password(self , value):
        if len(value) < 8:
            raise serializers.ValidationError("Password  length must be greater than 8.")
        if not re.search(r'[A-Z]',value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'[a-z]' ,value):
            raise serializers.ValidationError("Password must contain at least one lowercase letter.")
        if not re.search(r'[0-9]' ,value):
            raise serializers.ValidationError("Password must contain at least one number.")
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]',value):
            raise serializers.ValidationError('Password must contain at least one special character.')
        
        return value
    def validate_resume(self , value):
        if value is None:
            return value  # make resume optional
        
        if not isinstance(value ,UploadedFile):
            raise serializers.ValidationError("Invalid file format.")
        max_size = 10 * 1024 * 1024
        if value.size > max_size:
            return serializers.ValidationError('Resume file is too large. Maximum size is 10 MB')
        
        valid_extensions = set('.pdf' , '.doc' , '.docx')
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in valid_extensions:
            raise serializers.ValidationError(
               f"Unsupported file format. Allowed formats: {', '.join(valid_extensions)}"  
            )
        #  for security the filename should not contain spacial char's
        if not re.match(r'^[\w\-. ]+$', value.name):
            raise serializers.ValidationError("Invalid file name. Only letters, numbers, hyphens, underscores, and spaces are allowed.")
        return value
    
    def validate_picture(self , value):
        if value is None:
            return value
        if not isinstance(value ,UploadedFile):
            raise serializers.ValidationError("Invalid file format.")
        max_size = 10 * 1024 * 1024
        if value.size > max_size:
            raise serializers.ValidationError(
                "Profile picture is too large. Maximum size is 10MB."
            )
        valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp']
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in valid_extensions:
            raise serializers.ValidationError(
                f"Unsupported image format. Allowed formats: {', '.join(valid_extensions)}"
            )
        if not re.match(r'^[\w\-. ]+$', value.name):
            raise serializers.ValidationError("Invalid file name. Only letters, numbers, hyphens, underscores, and spaces are allowed.")
        
        return value
    def create(self , validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)
    def update(self,instance,validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data["password"])
        return super().update(instance , validated_data)
class CompanyRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only = True,
        required = True,
        min_length = 8,
        style = {'input_type' :'password'},
        help_text="Password must be at least 8 characters long and contain at least one uppercase letter, one lowercase letter, one number, and one special character.",
    )
    class Meta:
        model = CompanyRegistration
        fields = [
        'id', 'company_name', 'company_email',
        'company_logo','password' 
        'created_at', 'updated_at'
        ]
        read_only_fields = ['id','created_at', 'updated_at']
    def validate_password(self , value):
        if len(value) < 8:
            raise serializers.ValidationError("Password  length must be greater than 8.")
        if not re.search(r'[A-Z]',value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'[a-z]' ,value):
            raise serializers.ValidationError("Password must contain at least one lowercase letter.")
        if not re.search(r'[0-9]' ,value):
            raise serializers.ValidationError("Password must contain at least one number.")
        
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]',value):
            raise serializers.ValidationError('Password must contain at least one special character.')
        
        return value
    def validate_picture_logo(self , value):
        if value is None:
            return value
        if not isinstance(value ,UploadedFile):
            raise serializers.ValidationError("Invalid file format.")
        max_size = 10 * 1024 * 1024
        if value.size > max_size:
            raise serializers.ValidationError(
                "Profile picture is too large. Maximum size is 10MB."
            )
        valid_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp','.svg']
        ext = os.path.splitext(value.name)[1].lower()
        if ext not in valid_extensions:
            raise serializers.ValidationError(
                f"Unsupported image format. Allowed formats: {', '.join(valid_extensions)}"
            )
        if not re.match(r'^[\w\-. ]+$', value.name):
            raise serializers.ValidationError("Invalid file name. Only letters, numbers, hyphens, underscores, and spaces are allowed.")
        
        return value
    def create(self , validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)
    def update(self,instance,validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data["password"])
        return super().update(instance , validated_data)