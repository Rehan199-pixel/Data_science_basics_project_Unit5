"""Execute the notebook in its repository directory and retain inline outputs."""
from pathlib import Path

import nbformat
from nbclient import NotebookClient


def main():
    root = Path(__file__).resolve().parent
    path = root / 'retail_insights.ipynb'
    notebook = nbformat.read(path, as_version=4)
    client = NotebookClient(notebook, timeout=180, kernel_name='python3',
                            resources={'metadata': {'path': str(root)}})
    client.execute()
    nbformat.write(notebook, path)
    print(f'Executed and saved {path.name}')


if __name__ == '__main__':
    main()
