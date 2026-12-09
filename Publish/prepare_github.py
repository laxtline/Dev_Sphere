"""Update the existing GitHub checkout with distributable project files only."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

PROJECT=Path(__file__).resolve().parents[1]
DEFAULT_CHECKOUT=PROJECT.parent/'Dev_Sphere-publish'
SKIP={'downloads','backups','__pycache__','.git','studio-private','node_modules','build','dist','.venv'}
EXCLUDE={'user-state.json','user-state.json.tmp','imported-files.json','import_sources.json','.github-publish-state.json',
         'server.log','github-upload.png','publication-status.json','desktop.ini'}


def public_files(root):
    import os
    for folder,dirs,files in os.walk(root):
        dirs[:]=[d for d in dirs if d not in SKIP]
        for name in files:
            if name not in EXCLUDE and not name.endswith(('.pyc','.log','.merge-tmp')):
                yield Path(folder)/name


def prepare(checkout):
    checkout = checkout.resolve()
    if not (checkout/'.git').exists():
        raise ValueError(f'No Git checkout at {checkout}. Use --checkout to select one.')
    build = json.loads((PROJECT/'Installer/windows-build.json').read_bytes())
    version = build['version']
    changed=0
    for file in public_files(PROJECT):
        dest=checkout/file.relative_to(PROJECT)
        if dest.exists() and dest.stat().st_size==file.stat().st_size and hashlib.sha256(dest.read_bytes()).digest()==hashlib.sha256(file.read_bytes()).digest():continue
        dest.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(file,dest);changed+=1
    # Keep the repository-level Pages workflow (its working directory is Website).
    workflow=checkout/'.github/workflows/pages.yml'
    text=workflow.read_text(encoding='utf-8').replace('python -m unittest test_server test_merge -v','python -m unittest test_server test_merge test_expansion -v')
    workflow.write_text(text,encoding='utf-8')
    workflow=checkout/'.github/workflows/publish-windows-package.yml'
    text=workflow.read_text(encoding='utf-8')
    import re
    text=re.sub(r'echo "[a-f0-9]{64}  Installer/Pratice-Code-Setup.exe"', 'echo "'+build['sha256']+'  Installer/Pratice-Code-Setup.exe"',text)
    workflow.write_text(text,encoding='utf-8')
    pom=checkout/'packages/pom.xml'
    text=pom.read_text(encoding='utf-8');text=re.sub(r'<version>1\.(?:[23]\.0|4\.[01])</version>',f'<version>{version}</version>',text,count=1)
    pom.write_text(text,encoding='utf-8')
    readme='''# Pratice Code

One workspace for coding, learning, exams and placement practice.

- [Open the live website](https://laxtline.github.io/Dev_Sphere/)
- [Download the Windows installer](https://github.com/laxtline/Dev_Sphere/releases/download/v__VERSION__/Pratice-Code-Setup.exe)
- [Release notes and offline website download](https://github.com/laxtline/Dev_Sphere/releases/tag/v__VERSION__)

## Version __VERSION__

The web and Windows app share the updated library: __QUESTIONS__ catalog questions plus study topics, 404 Python-pack questions, difficulty filters, PDF-guided company tracks, source versions and shared progress. All 14,652 retained files/books link to question records. The separate Files & books tab is removed. 344 repeated entries were merged while retaining statements, answers, solutions and old IDs.

160 original pack exercises include 489 passing test cases. Title/link-only source records, derived study exercises and estimated levels are labeled. Imported references and supplied-PDF answers are preserved without claiming independent verification.

## Open the project

- **Windows:** install `Installer/Pratice-Code-Setup.exe`, or open `App/Pratice Code.exe` from the complete project. Python and WebView2 are bundled.
- **Local website:** run `OPEN_WEBSITE.cmd` from the complete project or use the release's offline website ZIP.
- **Progress:** use Progress → Back up all progress. In-place installations preserve existing private saved work.

`Website/` contains the web source and deployment builder. `App/` contains the desktop edition. `Installer/` contains the verified Windows installer and checksum. Large installer/runtime files use Git LFS. Private progress, browser profiles, logs and machine-specific import configuration are excluded from the repository and downloads.

See [Website documentation](Website/README.md) for supported language modes, source notices, local setup and verification commands.
'''
    readme=readme.replace('__VERSION__',version).replace('__QUESTIONS__',f"{build['questions']:,}")
    (checkout/'README.md').write_text(readme,encoding='utf-8')
    report=dict(version=version,filesUpdated=changed,sourceFiles=sum(1 for _ in public_files(PROJECT)),installerSha256=build['sha256'])
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checkout',type=Path,default=DEFAULT_CHECKOUT)
    prepare(parser.parse_args().checkout)
