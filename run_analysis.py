"""Execute the notebook in place and regenerate aggregate results."""
from pathlib import Path
import os
import sys
import nbformat
from nbclient import NotebookClient

root = Path(__file__).resolve().parent
os.chdir(root)
path = root / "analysis.ipynb"
nb = nbformat.read(path, as_version=4)
client = NotebookClient(nb, timeout=600, kernel_name="python3")
client.create_kernel_manager()
client.km.kernel_spec.argv[0] = sys.executable
client.execute()
nbformat.write(nb, path)
print("Saved analysis.ipynb with executed results.")
