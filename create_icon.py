"""
Génère l'icône macOS pour Sanctuaire Sync
et construit le bundle SanctuaireSync.app
"""
import os, sys, math, shutil, subprocess
from PIL import Image, ImageDraw, ImageFilter

ICON_SIZES = [16, 32, 64, 128, 256, 512, 1024]
BG_DARK   = (29, 77, 52)
BG_LIGHT  = (45, 106, 79)
LEAF      = (255, 255, 255)
LEAF_TINT = (180, 230, 200)
SEED      = (144, 213, 171)

def make_leaf_polygon(cx, cy, rx, ry, angle_deg):
    """Ellipse discrétisée + rotation pour une feuille orientée."""
    angle_rad = math.radians(angle_deg)
    pts = []
    for i in range(64):
        t = 2 * math.pi * i / 64
        px = rx * math.cos(t)
        py = ry * math.sin(t)
        rx2 =  px * math.cos(angle_rad) - py * math.sin(angle_rad)
        ry2 =  px * math.sin(angle_rad) + py * math.cos(angle_rad)
        pts.append((cx + rx2, cy + ry2))
    return pts

def create_icon_image(size):
    img  = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)

    s = size
    m = int(s * 0.04)
    r = int(s * 0.22)

    # ── fond : dégradé simulé par deux rectangles arrondis superposés
    draw.rounded_rectangle([m, m, s-m, s-m], radius=r, fill=BG_DARK)
    draw.rounded_rectangle([m, m, s-m, s*3//4], radius=r, fill=BG_LIGHT)
    draw.rounded_rectangle([m, m, s-m, s-m], radius=r, fill=None,
                           outline=(*BG_DARK, 200), width=max(1, s//80))

    cx = s // 2

    # ── tige centrale
    sw   = max(2, s // 28)
    stop = int(s * 0.20)
    sbot = int(s * 0.75)
    draw.rounded_rectangle(
        [cx - sw//2, stop, cx + sw//2, sbot],
        radius=sw//2, fill=LEAF
    )

    # ── feuille gauche (inclinée vers le bas-gauche)
    lrx, lry = int(s * 0.16), int(s * 0.08)
    lx, ly   = int(cx - s * 0.10), int(s * 0.42)
    draw.polygon(make_leaf_polygon(lx, ly, lrx, lry, -30), fill=LEAF)

    # ── feuille droite (inclinée vers le bas-droite)
    rx2, ry2 = int(s * 0.16), int(s * 0.08)
    lx2, ly2 = int(cx + s * 0.10), int(s * 0.35)
    draw.polygon(make_leaf_polygon(lx2, ly2, rx2, ry2, 30), fill=LEAF_TINT)

    # ── pousse du haut (petite feuille centrale)
    draw.polygon(make_leaf_polygon(cx, int(s * 0.22), int(s*0.07), int(s*0.12), 0),
                 fill=LEAF)

    # ── graine (ellipse en bas de la tige)
    sr = int(s * 0.07)
    sy = int(s * 0.70)
    draw.ellipse([cx - sr, sy - sr//2, cx + sr, sy + sr//2], fill=SEED)

    # ── léger flou pour adoucir les bords des polygones
    img = img.filter(ImageFilter.GaussianBlur(radius=max(1, s//200)))

    return img

def build_iconset(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    for sz in ICON_SIZES:
        img = create_icon_image(sz)
        img.save(os.path.join(out_dir, f"icon_{sz}x{sz}.png"))
        if sz <= 512:
            img2 = create_icon_image(sz * 2)
            img2.save(os.path.join(out_dir, f"icon_{sz}x{sz}@2x.png"))
    print(f"  Iconset généré dans {out_dir}")

def build_icns(iconset_dir, icns_path):
    result = subprocess.run(
        ["iconutil", "-c", "icns", iconset_dir, "-o", icns_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        print(f"  ⚠️  iconutil : {result.stderr}")
    else:
        print(f"  Icône créée : {icns_path}")

def build_app_bundle(project_dir, icns_path):
    app_path = os.path.join(project_dir, "SanctuaireSync.app")
    macos_dir = os.path.join(app_path, "Contents", "MacOS")
    res_dir   = os.path.join(app_path, "Contents", "Resources")
    os.makedirs(macos_dir, exist_ok=True)
    os.makedirs(res_dir, exist_ok=True)

    # Copier l'icône
    shutil.copy2(icns_path, os.path.join(res_dir, "AppIcon.icns"))

    # Exécutable principal
    exec_path = os.path.join(macos_dir, "SanctuaireSync")
    with open(exec_path, "w") as f:
        f.write(
            '#!/bin/bash\n'
            '# Ouvre un vrai Terminal et lance Lancer.sh depuis le dossier du projet\n'
            'APP_CONTENTS="$(cd "$(dirname "$0")/.." && pwd)"\n'
            'PROJECT_DIR="$(dirname "$(dirname "$APP_CONTENTS")")"\n'
            '\n'
            '# Heredoc AppleScript : gère les espaces dans le chemin\n'
            'osascript << APPLESCRIPT\n'
            'tell application "Terminal"\n'
            '    activate\n'
            '    do script "cd " & quoted form of "$PROJECT_DIR" & " && bash Lancer.sh"\n'
            'end tell\n'
            'APPLESCRIPT\n'
        )
    os.chmod(exec_path, 0o755)

    # Info.plist
    plist = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleExecutable</key>        <string>SanctuaireSync</string>
  <key>CFBundleName</key>              <string>Sanctuaire Sync</string>
  <key>CFBundleDisplayName</key>       <string>Sanctuaire Sync</string>
  <key>CFBundleIdentifier</key>        <string>org.sanctuaire-non-ogm.sync</string>
  <key>CFBundleVersion</key>           <string>1.0</string>
  <key>CFBundleShortVersionString</key><string>1.0</string>
  <key>CFBundleIconFile</key>          <string>AppIcon</string>
  <key>CFBundlePackageType</key>       <string>APPL</string>
  <key>NSHighResolutionCapable</key>   <true/>
  <key>LSMinimumSystemVersion</key>    <string>11.0</string>
</dict>
</plist>
"""
    with open(os.path.join(app_path, "Contents", "Info.plist"), "w") as f:
        f.write(plist)

    # Marquer comme non-quarantiné (si possible)
    subprocess.run(["xattr", "-dr", "com.apple.quarantine", app_path],
                   capture_output=True)

    print(f"  Bundle créé : {app_path}")
    return app_path

if __name__ == "__main__":
    project_dir = os.path.dirname(os.path.abspath(__file__))
    tmp_iconset = os.path.join(project_dir, "_build", "AppIcon.iconset")
    icns_path   = os.path.join(project_dir, "_build", "AppIcon.icns")
    os.makedirs(os.path.join(project_dir, "_build"), exist_ok=True)

    print("🌱 Génération de l'icône Sanctuaire Sync…")
    build_iconset(tmp_iconset)
    build_icns(tmp_iconset, icns_path)

    print("📦 Construction du bundle .app…")
    app_path = build_app_bundle(project_dir, icns_path)

    # Nettoyage intermédiaire
    shutil.rmtree(os.path.join(project_dir, "_build"), ignore_errors=True)

    print()
    print("✅ Terminé !")
    print(f"   Double-cliquez sur :  {app_path}")
    print("   (Premier lancement → clic droit → Ouvrir pour contourner Gatekeeper)")
