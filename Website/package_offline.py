"""Package the working combined folder with its offline engines and public content."""
import json, os, zipfile
from pathlib import Path

ROOT=Path(__file__).resolve().parent
SKIP={'downloads','backups','__pycache__','.git','studio-private','node_modules','build','dist','.venv'}
EXCLUDE={'user-state.json','user-state.json.tmp','imported-files.json','import_sources.json','.github-publish-state.json','server.log','github-upload.png'}
def public_metadata(value):
    if isinstance(value,dict):
        return {key:({Path(folder.replace('\\','/')).name:public_metadata(report) for folder,report in item.items()} if key=='additionalImports' and isinstance(item,dict) else public_metadata(item)) for key,item in value.items()}
    if isinstance(value,list):return [public_metadata(item) for item in value]
    return value
PORTABLE_DIRECTORIES = {'data', 'web', 'third_party_notices'}
PORTABLE_FILES = {
    'README.md', 'INSTALL.md', 'THIRD_PARTY.md', 'Start.pdf', 'practice.json',
    'Install and Start.cmd', 'Start Pratice Code.cmd', 'Stop Pratice Code.cmd',
    'start.sh', 'install.py', 'launch.py', 'server.py', 'local_tools.py',
    'package_offline.py',
}

def public_files(root=ROOT, *, portable=False):
    for folder, dirs, names in os.walk(root):
        parent = Path(folder)
        dirs[:] = [name for name in dirs if name not in SKIP and
                   not (portable and name.casefold() == 'docs')]
        if portable and parent == root:
            dirs[:] = [name for name in dirs if name in PORTABLE_DIRECTORIES]
            names = [name for name in names if name in PORTABLE_FILES]
        if portable and parent == root/'data':
            dirs[:] = [name for name in dirs if name in {'problems', 'resources'}]
            names = [name for name in names if name == 'catalog.json']
        for name in names:
            file = parent / name
            if (name not in EXCLUDE and not name.endswith(('.log', '.merge-tmp', '.pyc'))
                    and file.is_file() and not file.is_symlink()):
                yield file


def package(output=None, extras=None, *, root=ROOT, portable=False):
    root = Path(root).resolve()
    output = Path(output) if output else root/'downloads'/'Pratice-Code-Offline.zip'
    output.parent.mkdir(parents=True, exist_ok=True)
    archive_path = output.resolve()
    files = sorted(file for file in public_files(root, portable=portable)
                   if file != archive_path)
    with zipfile.ZipFile(output,'w',zipfile.ZIP_DEFLATED,compresslevel=5) as archive:
        for file in files:
            relative=file.relative_to(root).as_posix();name='Pratice-Code-Offline/'+relative
            if relative in ('data/catalog.json','data/import-report.json'):
                archive.writestr(name,json.dumps(public_metadata(json.loads(file.read_text(encoding='utf-8'))),ensure_ascii=False,separators=(',',':')))
            else:archive.write(file,name)
        for name,file in (extras or {}).items():archive.write(file,'Pratice-Code-Offline/'+name)
    with zipfile.ZipFile(output) as archive:
        invalid=archive.testzip()
        if invalid:raise RuntimeError('Archive verification failed: '+invalid)
    return {'archive':str(output),'files':len(files)+len(extras or {}),'sizeMiB':round(output.stat().st_size/1048576,2),'verified':True}

if __name__=='__main__':print(json.dumps(package()))
