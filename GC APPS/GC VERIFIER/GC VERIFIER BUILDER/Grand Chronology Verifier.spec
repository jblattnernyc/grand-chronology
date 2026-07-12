# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['../gc_verifier.py'],
    pathex=[],
    binaries=[],
    datas=[],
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
    name='Grand Chronology Verifier',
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
    icon=['Grand_Chronology_Verifier.icns'],
)
coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=True,
    upx_exclude=[],
    name='Grand Chronology Verifier',
)
app = BUNDLE(
    coll,
    name='Grand Chronology Verifier.app',
    icon='Grand_Chronology_Verifier.icns',
    bundle_identifier='com.johnblattner.grandchronology.verifier',
)
