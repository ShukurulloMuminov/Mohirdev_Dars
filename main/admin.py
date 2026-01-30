from django.contrib import admin
from main.models import *

# Register your models here.
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('id', "ism", "sana", 'yosh')
    search_fields = ('ism',)

admin.site.register(Kurs)
admin.site.register(Profile, ProfileAdmin)
admin.site.register(Izoh)
admin.site.register(Xarid)
admin.site.register(Tanlangan)

