# -*- mode: python ; coding: utf-8 -*-

from PyInstaller.utils.hooks import collect_data_files, collect_submodules


datas = [
    ("config", "config"),
    ("configs", "configs"),
    ("bin", "bin"),
    ("gui/assets", "gui/assets"),
    ("vpn_icon.ico", "."),
]

datas += collect_data_files("PyQt5.QtWebEngine")
datas += collect_data_files("PyQt5.Qt5")

hiddenimports = [
    "PyQt5.QtWebEngineWidgets",
    "PyQt5.QtWebChannel",
]
hiddenimports += collect_submodules("PyQt5.QtWebEngineWidgets")


a = Analysis(
    ["main.py"],
    pathex=["D:\\III yr works\\VPN\\vpn_client"],
    binaries=[],
    datas=datas,
    hiddenimports=hiddenimports,
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "xgboost",
        "joblib",
        "sklearn",
        "scipy",
        "pandas",
        "matplotlib",
        "pyarrow",
        "sqlalchemy",
        "torch",
        "torchvision",
        "torchaudio",
        "tensorflow",
        "jax",
    ],
    noarchive=False,
    optimize=0,
)
pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    [],
    exclude_binaries=True,
    name="NextGen-VPN",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=False,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon="vpn_icon.ico",
    uac_admin=True,
)

coll = COLLECT(
    exe,
    a.binaries,
    a.datas,
    strip=False,
    upx=False,
    upx_exclude=[],
    name="NextGen-VPN",
)
