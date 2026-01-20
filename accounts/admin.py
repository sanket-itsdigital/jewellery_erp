from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models.user import User, BankDetails, KycDocument


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """Admin configuration for User model"""

    list_display = (
        "id",
        "username",
        "email",
        "first_name",
        "last_name",
        "phone_number",
        "vendor_code",
        "is_staff",
        "is_active",
        "created_at",
    )
    list_filter = ("is_staff", "is_active", "is_superuser", "created_at")
    search_fields = (
        "username",
        "email",
        "first_name",
        "last_name",
        "phone_number",
        "vendor_code",
    )
    ordering = ("-created_at",)
    readonly_fields = ("id", "created_at", "updated_at", "date_joined", "last_login")

    fieldsets = (
        (None, {"fields": ("username", "password")}),
        (
            "Personal Info",
            {
                "fields": (
                    "first_name",
                    "last_name",
                    "email",
                    "phone_number",
                    "address",
                    "vendor_code",
                )
            },
        ),
        (
            "Permissions",
            {
                "fields": (
                    "is_active",
                    "is_staff",
                    "is_superuser",
                    "groups",
                    "user_permissions",
                )
            },
        ),
        (
            "Important dates",
            {"fields": ("last_login", "date_joined", "created_at", "updated_at")},
        ),
    )

    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "password1",
                    "password2",
                    "first_name",
                    "last_name",
                    "phone_number",
                ),
            },
        ),
    )


@admin.register(BankDetails)
class BankDetailsAdmin(admin.ModelAdmin):
    """Admin configuration for BankDetails model"""

    list_display = (
        "id",
        "user",
        "bank_name",
        "account_holder_name",
        "account_number",
        "ifsc_code",
        "created_at",
        "updated_at",
    )
    list_filter = ("bank_name", "created_at")
    search_fields = (
        "user__username",
        "user__email",
        "account_number",
        "ifsc_code",
        "account_holder_name",
        "bank_name",
    )
    ordering = ("-created_at",)
    readonly_fields = ("id", "created_at", "updated_at")

    fieldsets = (
        ("User Information", {"fields": ("user",)}),
        (
            "Bank Details",
            {
                "fields": (
                    "bank_name",
                    "account_number",
                    "ifsc_code",
                    "account_holder_name",
                )
            },
        ),
        ("Timestamps", {"fields": ("id", "created_at", "updated_at")}),
    )


@admin.register(KycDocument)
class KycDocumentAdmin(admin.ModelAdmin):
    """Admin configuration for KycDocument model"""

    list_display = (
        "id",
        "user",
        "adhar_number",
        "verified",
        "created_at",
        "updated_at",
    )
    list_filter = ("verified", "created_at")
    search_fields = ("user__username", "user__email", "adhar_number")
    ordering = ("-created_at",)
    readonly_fields = ("id", "created_at", "updated_at")

    fieldsets = (
        ("User Information", {"fields": ("user",)}),
        ("KYC Details", {"fields": ("adhar_number", "document_file", "verified")}),
        ("Timestamps", {"fields": ("id", "created_at", "updated_at")}),
    )

    actions = ["mark_as_verified", "mark_as_unverified"]

    def mark_as_verified(self, request, queryset):
        """Mark selected KYC documents as verified"""
        queryset.update(verified=True)
        self.message_user(
            request, f"{queryset.count()} KYC document(s) marked as verified."
        )

    mark_as_verified.short_description = "Mark selected as verified"

    def mark_as_unverified(self, request, queryset):
        """Mark selected KYC documents as unverified"""
        queryset.update(verified=False)
        self.message_user(
            request, f"{queryset.count()} KYC document(s) marked as unverified."
        )

    mark_as_unverified.short_description = "Mark selected as unverified"
