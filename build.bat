@echo off
echo ============================================
echo    AutoClicker - EXE Olusturucu
echo ============================================
echo.

echo [1/4] Gerekli kutuphaneler yukleniyor...
python -m pip install pynput pyinstaller --quiet

echo.
echo [2/4] Eski build dosyalari temizleniyor...
if exist build rmdir /s /q build
if exist dist rmdir /s /q dist
if exist AutoClicker.spec del AutoClicker.spec
if exist auto_clicker.spec del auto_clicker.spec

echo.
echo [3/4] EXE dosyasi olusturuluyor (tek dosya)...
python -m PyInstaller -y --onefile --noconsole --uac-admin --icon icon.ico --name AutoClicker --version-file version_info.txt auto_clicker.py

echo.
echo [4/4] Temizlik yapiliyor...
if exist build rmdir /s /q build
if exist AutoClicker.spec del AutoClicker.spec

echo.
echo ============================================
echo  TAMAMLANDI! EXE dosyasi:
echo  dist\AutoClicker.exe
echo.
echo  Tek dosyadir, dogrudan paylasabilirsiniz.
echo ============================================
echo.
pause
