"""Initialize the VADS machine learning folder structure."""
from pathlib import Path


def main():
    root = Path(__file__).resolve().parent
    folders = {
        'ml': '__init__.py',
        'ml/data': '.gitkeep',
        'ml/notebooks': '.gitkeep',
        'ml/preprocessing': '__init__.py',
        'ml/training': '__init__.py',
        'ml/evaluation': '__init__.py',
        'ml/models': '.gitkeep',
        'ml/inference': '__init__.py',
    }
    for relative, marker in folders.items():
        folder = root / relative
        folder.mkdir(parents=True, exist_ok=True)
        try:
            with (folder / marker).open('x', encoding='utf-8'):
                pass
        except FileExistsError:
            pass
        print(f'Ready: {relative}/')
    print('ML folder structure is ready.')


if __name__ == '__main__':
    main()
