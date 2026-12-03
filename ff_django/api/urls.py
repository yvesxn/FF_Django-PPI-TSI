from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import (
    SpectacularAPIView, SpectacularSwaggerView, SpectacularRedocView,)
from .views import (
    LoginView,
    PerfilAdminView,
    CategoriaViewSet,
    MarcaViewSet,
    ProdutoViewSet,
    ProdutoListCreateView,
    ProdutoDetailView,
)


router = DefaultRouter(trailing_slash=False)
router.register(r'produtos', ProdutoViewSet, basename='produto')
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'marcas', MarcaViewSet, basename='marca')

urlpatterns = [
    path('schema/', SpectacularAPIView.as_view(), name='schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    #Rotas da API
    path('auth/login', LoginView.as_view(), name='auth-login'),
    path('auth/me', PerfilAdminView.as_view(), name='auth-me'),
    path('', include(router.urls)),
    path('produtos', ProdutoListCreateView.as_view(), name='produto-list'),
    path('produtos/<int:id>', ProdutoDetailView.as_view(), name='produto-detail')
]