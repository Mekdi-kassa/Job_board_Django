from rest_framework import serializers
from django.contrib.auth.hashers import make_password ,check_password
import re ,os
from .models import UserRegistration , CompanyRegistration
from django.core.files.uploadedfile import UploadedFile
import html
from bleach import clean
import string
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

    # before the password we must validate the firstname and last name xss
    def validate_first_name(self, value):
        if not value:
            raise serializers.ValidationError("first_name is required")
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
            r'vbscript:',
            r'expression\s*\(',
            r'url\s*\(',
        ]
        for pattern in xss_patterns:
            if re.search(pattern , value ,re.IGNORECASE):
                raise serializers.ValidationError("Invalid characters detected in first name.")
            cleaned_value = html.escape(value.strip())
            if not re.match(r'^[A-Za-z\s\-\'\.]+$', cleaned_value):
                raise serializers.ValidationError("First name can only contain letters, spaces, hyphens, and apostrophes.")
            if len(cleaned_value) > 50:
                raise serializers.ValidationError("First name cannot exceed 50 characters.")
        
        return cleaned_value
    
    def validate_last_name(self, value):
        if not value:
            raise serializers.ValidationError("first_name is required")
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
            r'vbscript:',
            r'expression\s*\(',
            r'url\s*\(',
        ]
        for pattern in xss_patterns:
            if re.search(pattern , value ,re.IGNORECASE):
                raise serializers.ValidationError("Invalid characters detected in first name.")
            cleaned_value = html.escape(value.strip())
            if not re.match(r'^[A-Za-z\s\-\'\.]+$', cleaned_value):
                raise serializers.ValidationError("First name can only contain letters, spaces, hyphens, and apostrophes.")
            if len(value) < 3:
                raise serializers.ValidationError("Username must be at least 3 characters long.")
            if len(cleaned_value) > 30:
                raise serializers.ValidationError("First name cannot exceed 50 characters.")
        
        return cleaned_value
    def validate_username(self, value):
        if not value:
            raise serializers.ValidationError("first_name is required")
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
            r'vbscript:',
            r'expression\s*\(',
            r'url\s*\(',
        ]
        for pattern in xss_patterns:
            if re.search(pattern , value ,re.IGNORECASE):
                raise serializers.ValidationError("Invalid characters detected in first name.")
            cleaned_value = html.escape(value.strip())
            if not re.match(r'^[A-Za-z\s\-\'\.]+$', cleaned_value):
                raise serializers.ValidationError("First name can only contain letters, spaces, hyphens, and apostrophes.")
            if len(cleaned_value) > 50:
                raise serializers.ValidationError("First name cannot exceed 50 characters.")
        
        return cleaned_value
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
        if value.name.count('.') > 1:
            base_name = os.path.splitext(value.name)[0]
            if '.' in base_name:
                raise serializers.ValidationError("Invalid file name. Multiple file extensions detected.")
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
        

        if value.name.count('.') > 1:
            base_name = os.path.splitext(value.name)[0]
            if '.' in base_name:
                raise serializers.ValidationError("Invalid file name. Multiple file extensions detected.")
            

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

    def Validate_company_name(self,value):
        if not value:
            raise serializers.ValidationError("insert the name of the company.")
        
        
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
            r'vbscript:',
            r'expression\s*\(',
            r'url\s*\(',
        ]
        
        for pattern in xss_patterns:
            if re.search(pattern , value , re.IGNORECASE):
                raise serializers.ValidationError("Invalid characters detected in company name.")
        
        clean_value = html.escape(value.strip())
        
        if not re.match(r'^[A-Za-z0-9\s\-\'\.&,]+$', clean_value):
            raise serializers.ValidationError("Company name contains invalid characters.")
        
        if len(clean_value) > 50:
            raise serializers.ValidationError("Company name cannot exceed 50 characters.")
        
        return clean_value
    def validate_company_email(self , value):
        if not value:
            raise serializers.ValidationError("email is required‼️")
        
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(email_pattern , value):
            raise serializers.ValidationError("Enter a vaild email address")
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
            r'on\w+\s*=',
        ]
        for pattern in xss_patterns:
            if re.search(pattern , value , re.IGNORECASE):
                raise serializers.ValidationError("Invalid characters detected in email.")


        return value.lower().strip()    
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
        
        xss_patterns = [
            r'<script.*?>.*?</script>',
            r'javascript:',
        ]
        for pattern in xss_patterns:
            if re.search(pattern , value , re.IGNORECASE):
                raise serializers.ValidationError("password conatin invalid character.")
            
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
        

        if value.name.count('.') > 1:
            base_name = os.path.splitext(value.name)[0]
            if '.' in base_name:
                raise serializers.ValidationError("Invalid file name. Multiple file extensions detected.")
        
        return value
    def create(self , validated_data):
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)
    
    def update(self,instance,validated_data):
        if 'password' in validated_data:
            validated_data['password'] = make_password(validated_data["password"])
        return super().update(instance , validated_data)
    