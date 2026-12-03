from django.contrib import admin
from .models import Genre,Movie

class GenereAdmin(admin.ModelAdmin):
    list_display =('id','name')
class MovieAdmin(admin.ModelAdmin):
    exclude = ('date_created', )
    list_display = ('title','number_in_stock','daile_rate')

admin.site.register(Genre,GenereAdmin)
admin.site.register(Movie,MovieAdmin)
