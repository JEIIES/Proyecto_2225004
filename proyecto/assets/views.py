from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.http import FileResponse, Http404
from .models import Asset, Game
from .forms import AssetForm, CommentForm, RatingForm


# 🏠 Página principal - lista de juegos + últimos assets
def index(request):
    games = Game.objects.all().order_by('-created_at')
    recent_assets = Asset.objects.all().order_by('-created_at')[:10]  # últimos 10 assets

    context = {
        'games': games,
        'recent_assets': recent_assets,
    }
    return render(request, 'index.html', context)


# 🎮 Lista de juegos
def game_list(request):
    games = Game.objects.all().order_by('-created_at')
    return render(request, 'assets/game_list.html', {'games': games})


# 📄 Detalle de un juego con sus assets relacionados
def game_detail(request, game_id):
    game = get_object_or_404(Game, pk=game_id)
    assets = game.assets.all()  # assets relacionados con el juego
    return render(request, 'assets/game_detail.html', {'game': game, 'assets': assets})


# 📄 Detalle de un asset (comentarios, calificación, etc.)
def asset_detail(request, asset_id):
    asset = get_object_or_404(Asset, pk=asset_id)
    comments = asset.comments.all().order_by('-created_at')

    comment_form = CommentForm()
    rating_form = RatingForm()

    if request.method == 'POST':
        # 💬 Nuevo comentario
        if 'comment_submit' in request.POST:
            comment_form = CommentForm(request.POST)
            if comment_form.is_valid():
                comment = comment_form.save(commit=False)
                comment.user = request.user
                comment.asset = asset
                comment.save()
                return redirect('asset_detail', asset_id=asset.id)

        # ⭐ Nueva calificación o actualización
        elif 'rating_submit' in request.POST:
            rating_form = RatingForm(request.POST)
            if rating_form.is_valid():
                score = int(rating_form.cleaned_data['score'])
                asset.ratings.update_or_create(
                    user=request.user,
                    defaults={'score': score}
                )
                return redirect('asset_detail', asset_id=asset.id)

    context = {
        'asset': asset,
        'comments': comments,
        'comment_form': comment_form,
        'rating_form': rating_form,
        'avg_rating': asset.average_rating(),
    }
    return render(request, 'assets_detail.html', context)


# 📤 Subir nuevo asset
@login_required
def new_asset(request):
    if request.method == 'POST':
        form = AssetForm(request.POST, request.FILES)
        if form.is_valid():
            asset = form.save(commit=False)
            asset.author = request.user
            asset.save()
            return redirect('index')
    else:
        form = AssetForm()
    return render(request, 'new_asset.html', {'form': form})


# ✏️ Editar asset existente
@login_required
def edit_asset(request, asset_id):
    asset = get_object_or_404(Asset, pk=asset_id)

    if request.user != asset.author:
        return redirect('asset_detail', asset_id=asset.id)

    if request.method == 'POST':
        form = AssetForm(request.POST, request.FILES, instance=asset)
        if form.is_valid():
            form.save()
            return redirect('asset_detail', asset_id=asset.id)
    else:
        form = AssetForm(instance=asset)

    return render(request, 'edit_asset.html', {'form': form, 'asset': asset})


# ⬇️ Descargar archivo del asset
@login_required
def download_asset(request, asset_id):
    """Permite descargar el archivo y aumenta el contador de descargas."""
    asset = get_object_or_404(Asset, pk=asset_id)
    if not asset.file:
        raise Http404("Este asset no tiene archivo para descargar.")

    # Incrementa contador de descargas
    asset.downloads += 1
    asset.save(update_fields=['downloads'])

    # Devuelve el archivo al usuario
    response = FileResponse(asset.file.open('rb'), as_attachment=True, filename=asset.file.name.split('/')[-1])
    return response
from django.http import FileResponse, Http404

def download_asset(request, asset_id):
    from .models import Asset
    try:
        asset = Asset.objects.get(id=asset_id)
        if asset.file:
            return FileResponse(asset.file.open('rb'), as_attachment=True, filename=asset.file.name)
        else:
            raise Http404("Este asset no tiene archivo.")
    except Asset.DoesNotExist:
        raise Http404("Asset no encontrado")
