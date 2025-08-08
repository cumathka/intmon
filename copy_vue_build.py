import os
import shutil

# Django ana dizini
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Vue dist dizini
VUE_DIST_DIR = os.path.join(BASE_DIR, 'frontend', 'dist')

# Django templates dizini
TEMPLATES_DIR = os.path.join(BASE_DIR, 'templates')

# Django static/assets dizini
STATIC_ASSETS_DIR = os.path.join(BASE_DIR, 'frontend', 'dist', 'assets')

# 1. index.html'i templates içine kopyala
index_src = os.path.join(VUE_DIST_DIR, 'index.html')
index_dest = os.path.join(TEMPLATES_DIR, 'index.html')
os.makedirs(TEMPLATES_DIR, exist_ok=True)
shutil.copyfile(index_src, index_dest)
print(f"✅ copied index → {index_dest}")

# 2. assets klasörünü STATICFILES_DIRS'e uygun şekilde kopyala
django_assets_dir = os.path.join(BASE_DIR, 'static', 'assets')
if os.path.exists(django_assets_dir):
    shutil.rmtree(django_assets_dir)  # eski dosyaları sil
shutil.copytree(STATIC_ASSETS_DIR, django_assets_dir)
print(f"✅ copied assets  → {django_assets_dir}")
