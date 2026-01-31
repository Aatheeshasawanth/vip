from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from academy.models import Player, AcademySettings, Match, MatchPlayer, Parent, Payment, ProgressReport, CoachFeedback, ClassSession, Drill, FavoriteDrill, Playlist, PlaylistItem
from academy.forms import PlayerForm, AcademySettingsForm, MatchStartForm, CoachFeedbackForm, CreatePlaylistForm, AddToPlaylistForm

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'academy/login.html', {'error': 'Invalid credentials'})
    return render(request, 'academy/login.html')

@login_required(login_url='login')
def dashboard_view(request):
    category_filter = request.GET.get('category')
    phase_filter = request.GET.get('phase')
    
    players = Player.objects.all()
    current_year = AcademySettings.get_current_year()
    
    # Apply filters
    filtered_players = []
    for player in players:
        if category_filter and player.category != category_filter:
            continue
        if phase_filter and player.development_phase != phase_filter:
            continue
        filtered_players.append(player)
            
    context = {
        'players': filtered_players,
        'current_category': category_filter,
        'current_phase': phase_filter,
        'phases': Player.DEVELOPMENT_PHASES,
        'current_year': current_year,
    }
    return render(request, 'academy/dashboard.html', context)

@login_required(login_url='login')
def add_player(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = PlayerForm()
    return render(request, 'academy/add_player.html', {'form': form})

@login_required(login_url='login')
def update_settings(request):
    settings_obj, created = AcademySettings.objects.get_or_create(pk=1)
    if request.method == 'POST':
        form = AcademySettingsForm(request.POST, instance=settings_obj)
        if form.is_valid():
            form.save()
            return redirect('dashboard')
    else:
        form = AcademySettingsForm(instance=settings_obj)
    return render(request, 'academy/settings.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def matches_list(request):
    matches = Match.objects.order_by('-start_time')
    return render(request, 'academy/matches.html', {'matches': matches})

@login_required(login_url='login')
def start_match(request):
    if request.method == 'POST':
        form = MatchStartForm(request.POST)
        if form.is_valid():
            match = Match.objects.create(
                match_type=form.cleaned_data['match_type'],
                batch=form.cleaned_data.get('batch'),
                status='in_progress'
            )
            players = list(form.cleaned_data['players'])
            if match.match_type == 'singles':
                MatchPlayer.objects.bulk_create([
                    MatchPlayer(match=match, player=players[0], team=1),
                    MatchPlayer(match=match, player=players[1], team=2),
                ])
            else:
                MatchPlayer.objects.bulk_create([
                    MatchPlayer(match=match, player=players[0], team=1),
                    MatchPlayer(match=match, player=players[1], team=1),
                    MatchPlayer(match=match, player=players[2], team=2),
                    MatchPlayer(match=match, player=players[3], team=2),
                ])
            return redirect('scoreboard', match_id=match.id)
    else:
        form = MatchStartForm()
    return render(request, 'academy/start_match.html', {'form': form})

@login_required(login_url='login')
def scoreboard(request, match_id):
    match = Match.objects.get(id=match_id)
    team1 = match.participants.filter(team=1)
    team2 = match.participants.filter(team=2)
    if request.method == 'POST' and match.status == 'in_progress':
        if 'add_team1' in request.POST:
            match.current_score_team1 += 1
            match.save()
        elif 'add_team2' in request.POST:
            match.current_score_team2 += 1
            match.save()
        elif 'complete' in request.POST:
            match.sets.append([match.current_score_team1, match.current_score_team2])
            match.status = 'completed'
            match.save()
    return render(request, 'academy/scoreboard.html', {
        'match': match,
        'team1': team1,
        'team2': team2,
    })

@login_required(login_url='login')
def parent_dashboard(request, parent_id):
    parent = Parent.objects.get(id=parent_id)
    children = parent.players.all()
    feedback_form = CoachFeedbackForm()
    if request.method == 'POST' and 'add_feedback' in request.POST:
        player_id = request.POST.get('player_id')
        feedback_form = CoachFeedbackForm(request.POST)
        if feedback_form.is_valid():
            obj = feedback_form.save(commit=False)
            obj.player = Player.objects.get(id=player_id)
            obj.save()
            return redirect('parent_dashboard', parent_id=parent.id)
    data = []
    today = date.today()
    for child in children:
        attendance = Attendance.objects.filter(player=child).order_by('-date')[:30]
        upcoming = []
        if child.batch:
            upcoming = ClassSession.objects.filter(batch=child.batch, date__gte=today).order_by('date')[:5]
        payments = Payment.objects.filter(player=child).order_by('due_date')
        reports = ProgressReport.objects.filter(player=child).order_by('-date')[:5]
        feedbacks = CoachFeedback.objects.filter(player=child).order_by('-date')[:5]
        data.append({
            'player': child,
            'attendance': attendance,
            'upcoming': upcoming,
            'payments': payments,
            'reports': reports,
            'feedbacks': feedbacks,
        })
    return render(request, 'academy/parent_dashboard.html', {
        'parent': parent,
        'children_data': data,
        'feedback_form': feedback_form,
    })

@login_required(login_url='login')
def drills_list(request):
    category = request.GET.get('category')
    level = request.GET.get('level')
    qs = Drill.objects.all().order_by('-created_at')
    if category:
        qs = qs.filter(category=category)
    if level:
        qs = qs.filter(level=level)
    return render(request, 'academy/drills.html', {'drills': qs})

@login_required(login_url='login')
def drill_detail(request, drill_id):
    drill = Drill.objects.get(id=drill_id)
    steps = drill.steps.all()
    playlists = Playlist.objects.all()
    add_form = AddToPlaylistForm(initial={'drill': drill.id})
    if request.method == 'POST':
        if 'favorite' in request.POST:
            coach_id = request.POST.get('coach_id')
            if coach_id:
                FavoriteDrill.objects.get_or_create(coach_id=coach_id, drill=drill)
            return redirect('drill_detail', drill_id=drill.id)
        if 'add_to_playlist' in request.POST:
            add_form = AddToPlaylistForm(request.POST)
            if add_form.is_valid():
                playlist = add_form.cleaned_data['playlist']
                drill_obj = add_form.cleaned_data['drill']
                order = add_form.cleaned_data['order']
                PlaylistItem.objects.create(playlist=playlist, drill=drill_obj, order=order)
                return redirect('playlist_detail', playlist_id=playlist.id)
    return render(request, 'academy/drill_detail.html', {
        'drill': drill,
        'steps': steps,
        'playlists': playlists,
        'add_form': add_form,
    })

@login_required(login_url='login')
def playlists_list(request):
    playlists = Playlist.objects.all().order_by('-created_at')
    return render(request, 'academy/playlists.html', {'playlists': playlists})

@login_required(login_url='login')
def create_playlist(request):
    if request.method == 'POST':
        form = CreatePlaylistForm(request.POST)
        if form.is_valid():
            playlist = form.save()
            return redirect('playlist_detail', playlist_id=playlist.id)
    else:
        form = CreatePlaylistForm()
    return render(request, 'academy/create_playlist.html', {'form': form})

@login_required(login_url='login')
def playlist_detail(request, playlist_id):
    playlist = Playlist.objects.get(id=playlist_id)
    items = playlist.items.select_related('drill').all()
    return render(request, 'academy/playlist_detail.html', {
        'playlist': playlist,
        'items': items,
    })
