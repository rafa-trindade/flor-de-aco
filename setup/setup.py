import os
import platform
import subprocess
import sys
from pathlib import Path

VENV_DIR = Path(".venv")
REQUIREMENTS = Path("requirements.txt")


def run(cmd, **kwargs):
    print(f"  $ {' '.join(cmd)}")
    result = subprocess.run(cmd, **kwargs)
    if result.returncode != 0:
        print(f"\n❌ Erro ao executar: {' '.join(cmd)}")
        sys.exit(result.returncode)


def main():
    sistema = platform.system()
    print(f"\n🌸 Flor de Aço - Setup do ambiente")
    print(f"   Sistema detectado: {sistema}\n")

    # Define os executáveis de acordo com o OS
    if sistema == "Windows":
        python_exec = "python"
        venv_python = str(VENV_DIR / "Scripts" / "python.exe")
        pip_exec = str(VENV_DIR / "Scripts" / "pip.exe")
        activate_hint = r".venv\Scripts\activate"
    else:
        python_exec = "python3"
        venv_python = str(VENV_DIR / "bin" / "python")
        pip_exec = str(VENV_DIR / "bin" / "pip")
        activate_hint = "source .venv/bin/activate"

    # Verifica se o Python está disponível
    print("🔍 Verificando Python...")
    run([python_exec, "--version"])

    # Cria o ambiente virtual se não existir
    if VENV_DIR.exists():
        print(f"\n⚠️  Ambiente virtual já existe em '{VENV_DIR}'. Pulando criação.")
    else:
        print(f"\n📦 Criando ambiente virtual em '{VENV_DIR}'...")
        run([python_exec, "-m", "venv", str(VENV_DIR)])
        print("✅ Ambiente virtual criado.")

    # Atualiza o pip
    print("\n⬆️  Atualizando pip...")
    run([venv_python, "-m", "pip", "install", "--upgrade", "pip"], stdout=subprocess.DEVNULL)

    # Instala as dependências
    if not REQUIREMENTS.exists():
        print(f"\n❌ Arquivo '{REQUIREMENTS}' não encontrado na raiz do projeto.")
        sys.exit(1)

    print(f"\n📥 Instalando dependências de '{REQUIREMENTS}'...")
    run([pip_exec, "install", "-r", str(REQUIREMENTS)])

    print(f"""
✅ Ambiente configurado com sucesso!

Para ativar o ambiente virtual, execute:

   {activate_hint}
""")


if __name__ == "__main__":
    main()