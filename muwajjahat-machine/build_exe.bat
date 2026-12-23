@echo off
chcp 65001 >nul
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" python -m venv .venv
".venv\Scripts\pip.exe" install -e . pyinstaller
".venv\Scripts\pyinstaller.exe" --onefile --clean --noconfirm --name "MuwajjahatMakinesi" ^
  --paths "src" ^
  --collect-submodules "muwajjahat_machine" ^
  --collect-submodules "uvicorn" ^
  --hidden-import "sklearn.tree._utils" ^
  --hidden-import "sklearn.utils._typedefs" ^
  --hidden-import "sklearn.neighbors._partition_nodes" ^
  --hidden-import "sklearn.utils._heap" ^
  --hidden-import "sklearn.utils._sorting" ^
  --hidden-import "sklearn.utils._vector_sentinel" ^
  --add-data "src\muwajjahat_machine\web\static;muwajjahat_machine\web\static" ^
  --add-data "data;data" ^
  src\muwajjahat_machine\__main__.py
echo Tek dosya EXE hazir: dist\MuwajjahatMakinesi.exe
pause
