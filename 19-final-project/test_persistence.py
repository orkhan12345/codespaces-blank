from pathlib import Path
from tempfile import TemporaryDirectory
from main import save, load, total


with TemporaryDirectory() as folder:
    path = Path(folder) / "demo.txt"

    assert load(path) == []

    save(path, [100, 250, 50])

    assert load(path) == [100, 250, 50]
    assert total(load(path)) == 400

print("OK")