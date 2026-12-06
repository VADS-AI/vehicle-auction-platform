from pathlib import Path

# Run from the VADS project root.
root = Path.cwd()

folders = [
    'backend/api',
    'backend/models',
    'backend/services',
    'backend/database',
    'backend/config',
    'backend/utils',
    'tests/unit',
    'tests/integration',
]

for folder in folders:
    path = root / folder
    path.mkdir(parents=True, exist_ok=True)
    print(f'Ready: {folder}/')

# Initialize Python packages and keep empty folders visible to Git.
for folder in ['backend', *folders]:
    path = root / folder / '__init__.py'
    if not path.exists():
        path.touch(exist_ok=False)
        print(f'Created: {path.relative_to(root)}')

print('\nBackend folder setup complete.')
