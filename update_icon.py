#!/usr/bin/env python3
"""
Convertit une image en icône macOS pour SanctuaireSync.app
"""
import os
import sys
import subprocess
from PIL import Image
from pathlib import Path

def create_rounded_icon(input_image_path, size):
    """Crée une icône carrée avec coins arrondis"""
    img = Image.open(input_image_path).convert("RGBA")
    
    # Redimensionner en gardant le ratio
    img.thumbnail((size, size), Image.Resampling.LANCZOS)
    
    # Créer une image avec fond transparent
    icon = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    
    # Centrer l'image
    offset = ((size - img.width) // 2, (size - img.height) // 2)
    icon.paste(img, offset)
    
    # Créer un masque avec coins arrondis
    mask = Image.new("L", (size, size), 0)
    from PIL import ImageDraw
    draw = ImageDraw.Draw(mask)
    radius = int(size * 0.15)  # 15% de rayon pour les coins
    draw.rounded_rectangle([0, 0, size, size], radius=radius, fill=255)
    
    # Appliquer le masque
    icon.putalpha(mask)
    
    return icon

def build_iconset(input_image, iconset_dir):
    """Génère un iconset complet"""
    os.makedirs(iconset_dir, exist_ok=True)
    
    sizes = [16, 32, 64, 128, 256, 512]
    
    for size in sizes:
        # Résolution normale
        icon = create_rounded_icon(input_image, size)
        icon.save(os.path.join(iconset_dir, f"icon_{size}x{size}.png"))
        
        # Résolution @2x (Retina)
        if size <= 512:
            icon_2x = create_rounded_icon(input_image, size * 2)
            icon_2x.save(os.path.join(iconset_dir, f"icon_{size}x{size}@2x.png"))
    
    # 1024x1024 (pour Retina 512x512)
    icon_1024 = create_rounded_icon(input_image, 1024)
    icon_1024.save(os.path.join(iconset_dir, "icon_512x512@2x.png"))
    
    print(f"✅ Iconset créé dans {iconset_dir}")

def build_icns(iconset_dir, icns_path):
    """Convertit l'iconset en .icns"""
    result = subprocess.run(
        ["iconutil", "-c", "icns", iconset_dir, "-o", icns_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"❌ Erreur iconutil: {result.stderr}")
        return False
    print(f"✅ Icône créée: {icns_path}")
    return True

def main():
    project_dir = Path(__file__).parent
    input_image = project_dir / "Gerald De Vivies.jpg"
    
    if not input_image.exists():
        print(f"❌ Image non trouvée: {input_image}")
        sys.exit(1)
    
    # Créer l'iconset temporaire
    iconset_dir = project_dir / "TempIcon.iconset"
    build_iconset(str(input_image), str(iconset_dir))
    
    # Créer le .icns
    icns_path = project_dir / "SanctuaireSync.app" / "Contents" / "Resources" / "AppIcon.icns"
    if build_icns(str(iconset_dir), str(icns_path)):
        print("✅ Icône installée dans SanctuaireSync.app")
        
        # Nettoyer l'iconset temporaire
        import shutil
        shutil.rmtree(iconset_dir)
        print("✅ Fichiers temporaires nettoyés")
        
        print("\n🎉 Icône mise à jour avec succès !")
        print("   Relancez l'application pour voir le nouveau logo.")
    else:
        sys.exit(1)

if __name__ == "__main__":
    main()
