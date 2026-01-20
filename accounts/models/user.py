from django.db import models
from django.contrib.auth.models import AbstractUser

from backend.models.base_model import BaseModel


class User(AbstractUser, BaseModel):
    """Custom User model extending AbstractUser and BaseModel"""
    phone_number = models.CharField(max_length=15, unique=True, null=True, blank=True, verbose_name='Phone Number')
    address = models.TextField(null=True, blank=True, verbose_name='Address')
    vendor_code = models.CharField(max_length=20, unique=True, null=True, blank=True, verbose_name='Vendor Code')
    
    class Meta:
        db_table = 'users'
        verbose_name = 'User'
        verbose_name_plural = 'Users'

class BankDetails(BaseModel):
    """Model to store bank details of a user"""
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='bank_details', verbose_name='User')
    bank_name = models.CharField(max_length=100, verbose_name='Bank Name')
    account_number = models.CharField(max_length=20, unique=True, verbose_name='Account Number')
    ifsc_code = models.CharField(max_length=11, verbose_name='IFSC Code')
    account_holder_name = models.CharField(max_length=100, verbose_name='Account Holder Name')
    
    class Meta:
        db_table = 'bank_details'
        verbose_name = 'Bank Detail'
        verbose_name_plural = 'Bank Details'

class KycDocument(BaseModel):
    """Model to store KYC documents of a user"""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='kyc_documents', verbose_name='User')
    adhar_number = models.CharField(max_length=12, unique=True, verbose_name='Aadhar Number')
    document_file = models.FileField(upload_to='kyc_documents/', verbose_name='Document File')
    verified = models.BooleanField(default=False, verbose_name='Verified')
    
    class Meta:
        db_table = 'kyc_documents'
        verbose_name = 'KYC Document'
        verbose_name_plural = 'KYC Documents'
    