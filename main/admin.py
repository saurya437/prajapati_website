from django.contrib import admin
from .models import Registration, GalleryImage, Volunteer, StudentHelp, ContactMessage, Donation
from .models import News

# Basic registrations
admin.site.register(Registration)
admin.site.register(GalleryImage)
admin.site.register(StudentHelp)
admin.site.register(News)
admin.site.register(ContactMessage)


# Volunteer Admin
class VolunteerAdmin(admin.ModelAdmin):

    list_display = ('name', 'city', 'approved')

    list_filter = ('approved',)

    actions = ['approve_volunteers']


    def approve_volunteers(self, request, queryset):
        queryset.update(approved=True)


admin.site.register(Volunteer, VolunteerAdmin)


# Donation Admin
class DonationAdmin(admin.ModelAdmin):

    list_display = ("name", "amount", "show_public")

    list_filter = ("show_public",)


admin.site.register(Donation, DonationAdmin)