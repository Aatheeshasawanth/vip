from django import forms
from .models import Player, AcademySettings, Batch, Match, CoachFeedback, Playlist, Drill

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name', 'date_of_birth', 'batch', 'development_phase']
        widgets = {
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

class AcademySettingsForm(forms.ModelForm):
    class Meta:
        model = AcademySettings
        fields = ['current_year']

class MatchStartForm(forms.Form):
    match_type = forms.ChoiceField(choices=Match.MATCH_TYPES)
    batch = forms.ModelChoiceField(queryset=Batch.objects.all(), required=False)
    players = forms.ModelMultipleChoiceField(queryset=Player.objects.all())

    def clean(self):
        cleaned_data = super().clean()
        match_type = cleaned_data.get('match_type')
        players = cleaned_data.get('players') or []
        if match_type == 'singles' and len(players) != 2:
            raise forms.ValidationError('Select exactly 2 players for singles.')
        if match_type == 'doubles' and len(players) != 4:
            raise forms.ValidationError('Select exactly 4 players for doubles.')
        return cleaned_data

class CoachFeedbackForm(forms.ModelForm):
    class Meta:
        model = CoachFeedback
        fields = ['coach', 'comment']

class CreatePlaylistForm(forms.ModelForm):
    class Meta:
        model = Playlist
        fields = ['name', 'coach', 'batch', 'players']

class AddToPlaylistForm(forms.Form):
    playlist = forms.ModelChoiceField(queryset=Playlist.objects.all())
    drill = forms.ModelChoiceField(queryset=Drill.objects.all())
    order = forms.IntegerField(min_value=1)
