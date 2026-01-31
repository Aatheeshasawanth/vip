from django.contrib import admin
from academy.models import (Coach, Batch, Player, Attendance, AcademySettings, Match, MatchPlayer,  Parent, Payment, ProgressReport, CoachFeedback, ClassSession, Drill, DrillStep, FavoriteDrill, Playlist, PlaylistItem)


class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name', 'date_of_birth', 'category', 'development_phase', 'batch')
    list_filter = ('development_phase', 'batch')
    search_fields = ('name',)


class CoachAdmin(admin.ModelAdmin):
    list_display = ('name', 'email')
    search_fields = ('name', 'email')


class BatchAdmin(admin.ModelAdmin):
    list_display = ('name', 'coach', 'start_date')
    list_filter = ('coach',)
    search_fields = ('name',)


admin.site.register(Coach, CoachAdmin)
admin.site.register(Batch, BatchAdmin)
admin.site.register(AcademySettings)
admin.site.register(Player, PlayerAdmin)
admin.site.register(Attendance)
admin.site.register(Match)
admin.site.register(MatchPlayer)
admin.site.register(Parent)
admin.site.register(Payment)
admin.site.register(ProgressReport)
admin.site.register(CoachFeedback)
admin.site.register(ClassSession)
admin.site.register(Drill)
admin.site.register(DrillStep)
admin.site.register(FavoriteDrill)
admin.site.register(Playlist)
admin.site.register(PlaylistItem)
