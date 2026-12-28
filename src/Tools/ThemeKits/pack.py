"""Create a private npm candidate from a committed source tree."""
import hashlib, json, shutil, subprocess, sys, tempfile
from pathlib import Path
import yaml, jsonschema

here = Path(__file__).resolve().parent
root = here.parents[2]
out = Path(sys.argv[1]).resolve()
# The source SHA is embedded in each manifest. Repacking the same version
# from a subsequent documentation commit would silently change the bytes.
frozen = {
    "0.2.5": "db436cebcdd29d90252c47d36ea9b4303d1ec676",
    "0.2.6": "f7e9020ea548d0d6330f372a6eaf4174d4dafdd6",
    "0.2.1": "c422b7a34ecc60d79c0505a3e59ed914516e162e",
    "0.2.2": "0153b8920991fb72f28059fd01fbc3e6aa5491c1",
    "0.2.3": "f8c83e3a78e9937a198d6e5d46b52d3c40a0f257",
    "0.2.4": "f078cbd8a432e0689f6b7c34f53f5cafc66ec6af",
}
sha = subprocess.check_output(['git','rev-parse','HEAD'],cwd=root,text=True).strip()
version = json.loads((here / "ts/package.json").read_text())["version"]
if version in frozen and frozen[version] != sha:
    raise SystemExit(f"Rebuild {version} at {frozen[version]} or choose an unused version")
if subprocess.check_output(['git','status','--porcelain'],cwd=root):
    raise SystemExit('pack from a clean tree')
out.mkdir(exist_ok=True)
def write(p,data):
    p.write_text(yaml.safe_dump(data,sort_keys=False))
def validate(data,name):
    jsonschema.validate(data,json.loads((root/'schema'/f'{name}.schema.json').read_text()))
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)
    for f in ['src','package.json','package-lock.json','tsconfig.json']:
        src=here/'ts'/f
        (shutil.copytree if src.is_dir() else shutil.copy)(src,p/f)
    for f in [root/'LICENSE',here/'CANDIDATE.md']:
        shutil.copy(f,p/('README.md' if f.suffix=='.md' else f.name))
    pkg=json.loads((p/'package.json').read_text())
    version=pkg['version']
    subprocess.run(['npm','ci','--ignore-scripts','--no-audit'],cwd=p,check=True)
    subprocess.run(['npm','run','typecheck'],cwd=p,check=True)
    subprocess.run(['node_modules/.bin/tsc','--noEmit','false','--declaration','--outDir','dist'],cwd=p,check=True)
    shutil.copy(p/'package-lock.json',p/'build-lock.json')
    for target,anchor in [('10.24.0','@Html.StyleBundle("Base" + rtl)')]:
        folder=p/target
        folder.mkdir()
        m=yaml.safe_load((here/'capsule.yaml').read_text())
        m['capsule'].update(version=version,source_commit=sha)
        m['compatibility']['serenity'][0]['version']='='+target
        m['compatibility']['node']='>=24 <25'
        m['variables'][0]['discovery']['markers']=['Proof.Web.csproj','package.json']
        web='{{WebProjectPath}}/'
        css='wwwroot/saysol-themekits.css'
        m['ownership']['claims'].append(dict(kind='path',key=web+css,policy='exclusive'))
        install=m['installation']
        install['files']=[dict(id='theme',operation='copy',source='src/themes.css',target=web+css,conflict='fail')]
        def insert(name,file,anchor,content):
            install['edits'].append(dict(id=name,operation='insert-after',target=web+'Views/Shared/'+file+'.cshtml',anchor=anchor,expected_matches=1,content=content,human_gate='capsule-not-yet-verified',inverse='Remove exactly one unchanged insertion after its unique anchor'))
        insert('stylesheet','_LayoutHead',anchor,'\n<link rel="stylesheet" href="@Html.ResolveWithHash("~/saysol-themekits.css")" />')
        setting = ('Microsoft.Extensions.DependencyInjection.ServiceProviderServiceExtensions.'
                   'GetRequiredService<Microsoft.Extensions.Configuration.IConfiguration>'
                   '(Context.RequestServices)["SaySol:Theme"]')
        selection = (' data-saysol-theme="@(' + setting +
                     ' switch { "light" => "light", "dark" => "dark", "logistics" => "logistics", "future" => "future", _ => null })"')
        # Preserve the host default when disabled. Use Bootstrap's native palette
        # for link, field, grid and dialog colors before any client script runs.
        mode = (' data-bs-theme="@(' + setting +
                ' switch { "dark" or "future" => "dark", "light" or "logistics" => "light", _ => null })"')
        for file in ['_Layout','_LayoutNoNavigation']:
            insert('selection'+file,file,'<html',selection+mode)
        validate(m,'capsule-install')
        write(folder/'capsule.yaml',m)
        c=yaml.safe_load((root/'catalog.yaml').read_text())
        c['capsules']=[x for x in c['capsules'] if x['id']==m['capsule']['id']]
        c['capsules'][0].update(version=version,manifest='capsule.yaml',documentation='../README.md')
        c['compatibility_lanes']['net10']['serenity']='='+target
        validate(c,'catalog')
        write(folder/'catalog.yaml',c)
    result=subprocess.check_output(['npm','pack','--json','--ignore-scripts'],cwd=p)
    (out/f'{version}.inventory.json').write_bytes(result)
    file=json.loads(result)[0]['filename']
    data=(p/file).read_bytes()
    with (out/file).open('xb') as dest:
        dest.write(data)
    print(sha,file,hashlib.sha256(data).hexdigest())
