import zipfile
import subprocess
import sys
from pathlib import Path

DATASET = "rafatrindade/feminicidio-br"
DATA_DIR = Path("data")


def run(cmd):
    print(f"  $ {' '.join(str(c) for c in cmd)}")
    result = subprocess.run(cmd)
    if result.returncode != 0:
        print(f"\n❌ Erro ao executar: {' '.join(str(c) for c in cmd)}")
        sys.exit(result.returncode)


def get_kaggle_exec():
    bin_dir = Path(sys.executable).parent
    for name in ["kaggle.exe", "kaggle"]:
        candidate = bin_dir / name
        if candidate.exists():
            return candidate
    return None


def main():
    print("\n🌸 Flor de Aço - Download do dataset\n")

    # Verifica se o kaggle está instalado
    try:
        import kaggle  
    except ImportError:
        print("❌ Pacote 'kaggle' não encontrado.")
        print("   Execute primeiro: pip install kaggle")
        sys.exit(1)

    kaggle_exec = get_kaggle_exec()
    if not kaggle_exec:
        print("❌ Executável 'kaggle' não encontrado no ambiente virtual.")
        print("   Execute: pip install kaggle")
        sys.exit(1)

    # Verifica se a pasta data/ existe
    DATA_DIR.mkdir(exist_ok=True)

    # Faz o download
    print(f"📥 Baixando dataset '{DATASET}'...")
    run([kaggle_exec, "datasets", "download", "-d", DATASET, "-p", str(DATA_DIR)])

    # Descompacta
    zip_files = list(DATA_DIR.glob("*.zip"))
    if zip_files:
        for zip_path in zip_files:
            print(f"\n📂 Descompactando '{zip_path.name}'...")
            with zipfile.ZipFile(zip_path, "r") as z:
                z.extractall(DATA_DIR)
            zip_path.unlink()
            print(f"✅ '{zip_path.name}' extraído e removido.")
    else:
        print("\n⚠️  Nenhum arquivo .zip encontrado para descompactar.")

    print(f"\n✅ Dataset salvo em '{DATA_DIR.resolve()}'\n")


if __name__ == "__main__":
    main()