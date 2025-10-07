# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_submodules

# ---------------- Main App ----------------
a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('C:/Users/jozef.srogon/AppData/Local/Programs/Python/Python313/Lib/site-packages/vedo/fonts', 'vedo/fonts')
    ],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name='main',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

# ---------------- STL Viewer App ----------------
a2 = Analysis(
    ['models/stl_viewer_launcher.py'],  # adjust if your path is different
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=collect_submodules('models'),
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)
pyz2 = PYZ(a2.pure)

exe2 = EXE(
    pyz2,
    a2.scripts,
    [],
    exclude_binaries=True,
    name='stl_viewer_launcher',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
)

# ---------------- Combined COLLECT ----------------
coll = COLLECT(
    exe,
    exe2,
    a.binaries + a2.binaries,
    a.datas + a2.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='main',  # Folder name inside /dist
)
