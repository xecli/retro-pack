"""Builds the Retro Pack mod for CodXe IW5 (Modern Warfare 3, Xbox 360, title update 24) from source, in one step.

    python build.py --gsc-tool <gsc-tool.exe> --oat <OpenAssetTools folder> --stock <stock include tree>
                    [--out <folder>] [--console <folder>] [--also <mod.ff> ...]

  --gsc-tool  gsc-tool 1.4.10 (https://github.com/xensik/gsc-tool), the script compiler
  --oat       the folder of OpenAssetTools for IW5 Xbox 360 (the one with Linker.exe and Unlinker.exe)
  --stock     the game's own MP scripts as compiled files under their real names (maps/mp/_utility.gscbin and so
              on), which gsc-tool reads for the #include lines. Make it from your own common_mp.ff and patch_mp.ff:
              unpack both with the Unlinker and run "gsc-tool -m rename -g iw5 -s xb2" on their script files (the
              IW5 Xbox Script Collection's tools/make-stock.sh does this). It is game data: never commit or share it
  --out       the work folder (default: a folder "build" next to this file); every log goes there
  --console   where the console folder is written (default: _codxe/games/iw5/mods/retropack next to this file)
  --also      the mod.ff of another mod that runs in the same game (for example Bot Warfare); its scripts are
              added to the memory figures at the end

Steps:
  1. the five Retro Pack scripts include each other (_retropack and _retropack_functions both include the other).
     gsc-tool needs every included script as a compiled file, so a copy of the stock tree gets a small stand-in for
     each Retro Pack script first: only its function names, compiled;
  2. the six scripts are compiled for IW5 Xbox 360 (-m comp -g iw5 -s xb2) with that tree for the includes;
  3. fix_vectors.py (next to this file) sets the flag byte gsc-tool leaves at zero in front of each vector constant,
     then checks each file again; the build stops if a check fails;
  4. a zone file lists the six scripts (scriptfile lines) and the OpenAssetTools Linker links it into mod.ff;
  5. the Unlinker lists and unpacks the new mod.ff; every script must be in it and must decompile to the same text
     as the compiled file of step 3;
  6. the author's four compass images (.iwi, in the "(Outdated) MW3/images" folder) are written as .dds files of
     the same size, format and levels as the game's own images of the same names (32 x 32, DXT5, one level);
  7. mod.ff and the images go into the console folder, and the script sizes and their share of script memory are
     printed (also in <out>/memory.txt).
Only the Python standard library is used.
"""
import argparse
import hashlib
import os
import re
import shutil
import struct
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, 'source')
IMAGES = os.path.join(os.path.dirname(HERE), '(Outdated) MW3', 'images')
MENU = ['scripts/_init_retropack', 'maps/mp/retropack/_retropack', 'maps/mp/retropack/_retropack_cfg',
        'maps/mp/retropack/_retropack_functions', 'maps/mp/retropack/_retropack_utility']
SCRIPTS = MENU + ['maps/mp/gametypes/_damage']
IMAGE_NAMES = ['compassping_green_mp', 'compassping_green_hollow_mp', 'cb_compassping_green_mp',
               'cb_compassping_green_hollow_mp']
# A string that must be in the decompiled script read back from mod.ff (a sign that it is our script).
MARKERS = {'maps/mp/gametypes/_damage': 'scr_forcekillcam', 'scripts/_init_retropack': 'retropack_bots_fill'}
# CodXe IW5 caps the scripts a mod starts from scripts/ at this size.
MAX_SCRIPT_BYTES = 384 * 1024


def run(args, cwd=None):
    r = subprocess.run(args, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, errors='replace')
    return r.returncode, r.stdout


def log(out, name, text):
    with open(os.path.join(out, name), 'a', newline='\n') as f:
        f.write(text if text.endswith('\n') else text + '\n')


def fresh(path):
    if os.path.isdir(path):
        shutil.rmtree(path)
    os.makedirs(path)
    return path


def stub(text):
    """The function names of a script with empty bodies: enough for gsc-tool to resolve calls into it."""
    t = re.sub(r'/\*.*?\*/', '', text, flags=re.S)
    t = re.sub(r'//[^\n]*', '', t)
    out = []
    for m in re.finditer(r'(?m)^([A-Za-z_]\w*)[ \t]*\(([^)]*)\)[ \t]*\r?\n?[ \t]*\{', t):
        out.append('%s(%s)\n{\n}\n' % (m.group(1), m.group(2).strip()))
    return '\n'.join(out)


def compile_one(tool, work, rel, inc=None):
    """Compiles <work>/<rel>.gsc; returns the path of the .gscbin gsc-tool wrote."""
    built = os.path.join(work, 'compiled', 'iw5', os.path.basename(rel) + '.gscbin')
    if os.path.isfile(built):
        os.remove(built)
    args = [tool, '-m', 'comp', '-g', 'iw5', '-s', 'xb2']
    if inc:
        args += ['-w', inc]
    rc, text = run(args + [rel + '.gsc'], cwd=work)
    return rc, text, built


def decompile(tool, gscbin, work):
    """gsc-tool source of a compiled script (as gsc-tool writes it, or as the Unlinker writes it: the script name
    and a zero byte in front, where gsc-tool's own files have "GSC" and a zero byte)."""
    data = open(gscbin, 'rb').read()
    if not data.startswith(b'GSC\0'):
        data = b'GSC\0' + data[data.index(b'\0') + 1:]
    fresh(work)
    open(os.path.join(work, 'x.gscbin'), 'wb').write(data)
    rc, text = run([tool, '-m', 'decomp', '-g', 'iw5', '-s', 'xb2', 'x.gscbin'], cwd=work)
    src = os.path.join(work, 'decompiled', 'iw5', 'x.gsc')
    if rc or not os.path.isfile(src):
        print(text)
        sys.exit(f'gsc-tool could not decompile {gscbin}')
    return open(src, encoding='utf-8', errors='replace').read()


def script_share(data):
    """Bytes a script takes in the game's script memory: its compressed source block plus its bytecode, which the
    game places on a 32-byte boundary. Header (little endian): "GSC\\0" or "<name>\\0", then compressed length,
    source length, bytecode length."""
    off = 4 if data.startswith(b'GSC\0') else data.index(b'\0') + 1
    comp, _, code = struct.unpack_from('<3I', data, off)
    return comp, code, comp + ((code + 31) & ~31)


def iwi_to_dds(data, name):
    """The author's images: IWI version 8, DXT5, 32 x 32, one level, as the game's own images of the same names.
    The .dds is written with the same header as the game's (no mip chain is added: the game's images have none)."""
    if data[:4] != b'IWi\x08':
        sys.exit(f'{name}.iwi: not an IWI version 8 file')
    flags, fmt, _, width, height, depth = struct.unpack_from('<IbbHHH', data, 4)
    sizes = struct.unpack_from('<4I', data, 16)
    pixels = data[32:]
    if fmt != 0x0D or (width, height, depth) != (32, 32, 1) or len(pixels) != 1024 or sizes[0] != len(data):
        sys.exit(f'{name}.iwi: expected DXT5, 32 x 32, one level (got format {fmt:#x}, {width} x {height}, '
                 f'{len(pixels)} bytes of pixels)')
    header = struct.pack('<4s7I', b'DDS ', 124, 0x81007, height, width, 128, 1, 1) + bytes(44)
    header += struct.pack('<II4s5I', 32, 0x4, b'DXT5', 0, 0, 0, 0, 0)
    header += struct.pack('<5I', 0x1000, 0, 0, 0, 0)
    return header + pixels


def zone_scripts(unlinker, ff, work):
    """The script files of a mod.ff: {name: (compressed, bytecode, share)}."""
    fresh(work)
    rc, text = run([unlinker, '-o', work, ff])
    found = {}
    for root, _, files in os.walk(work):
        for f in files:
            if f.endswith('.gscbin'):
                p = os.path.join(root, f)
                name = os.path.relpath(p, work).replace('\\', '/')[:-len('.gscbin')]
                found[name] = script_share(open(p, 'rb').read())
    if rc or not found:
        print(text)
        sys.exit(f'the Unlinker found no script in {ff}')
    return found


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--gsc-tool', required=True)
    p.add_argument('--oat', required=True)
    p.add_argument('--stock', required=True)
    p.add_argument('--out', default=os.path.join(HERE, 'build'))
    p.add_argument('--console', default=os.path.join(HERE, '_codxe', 'games', 'iw5', 'mods', 'retropack'))
    p.add_argument('--also', action='append', default=[])
    a = p.parse_args()
    out = fresh(os.path.abspath(a.out))
    tool = os.path.abspath(a.gsc_tool)
    linker, unlinker = os.path.join(a.oat, 'Linker.exe'), os.path.join(a.oat, 'Unlinker.exe')
    fix = os.path.join(HERE, 'fix_vectors.py')
    for f in [tool, linker, unlinker, fix] + a.also:
        if not os.path.isfile(f):
            sys.exit(f'not found: {f}')
    if not os.path.isfile(os.path.join(a.stock, 'maps', 'mp', '_utility.gscbin')):
        sys.exit(f'{a.stock} has no maps/mp/_utility.gscbin: not a stock include tree (see --stock in the help)')

    # 1. include tree: the stock scripts plus a stand-in for each Retro Pack script.
    inc = os.path.join(out, 'inc')
    shutil.copytree(a.stock, inc)
    stubs = fresh(os.path.join(out, 'stubs'))
    for rel in MENU:
        os.makedirs(os.path.join(stubs, os.path.dirname(rel)), exist_ok=True)
        with open(os.path.join(stubs, rel + '.gsc'), 'w', newline='\n') as f:
            f.write(stub(open(os.path.join(SOURCE, rel + '.gsc'), encoding='utf-8').read()))
        rc, text, built = compile_one(tool, stubs, rel)
        log(out, 'stubs.log', f'== {rel}\n{text}')
        if rc or 'ERROR' in text or not os.path.isfile(built):
            print(text)
            sys.exit(f'gsc-tool failed on the stand-in for {rel} (see stubs.log)')
        os.makedirs(os.path.join(inc, os.path.dirname(rel)), exist_ok=True)
        shutil.copyfile(built, os.path.join(inc, rel + '.gscbin'))

    # 2. and 3. compile, then fix and check the vector constants of the copy that goes into mod.ff.
    work = os.path.join(out, 'src')
    shutil.copytree(SOURCE, work)
    assets = fresh(os.path.join(out, 'assets'))
    for rel in SCRIPTS:
        rc, text, built = compile_one(tool, work, rel, inc)
        log(out, 'gsc-tool.log', f'== {rel}\n{text}')
        if rc or 'ERROR' in text or not os.path.isfile(built):
            print(text)
            sys.exit(f'gsc-tool failed on source/{rel}.gsc (see gsc-tool.log)')
        dst = os.path.join(assets, rel + '.gscbin')
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copyfile(built, dst)
        rc_fix, text_fix = run([sys.executable, '-I', fix, '--no-keep', tool, dst])
        rc_chk, text_chk = run([sys.executable, '-I', fix, '--check', tool, dst])
        log(out, 'fix_vectors.log', f'== {rel}\n{text_fix}\n-- check\n{text_chk}')
        if rc_fix or rc_chk:
            print(text_fix + text_chk)
            sys.exit(f'fix_vectors.py failed on {rel} (see fix_vectors.log)')

    # 4. zone and Linker.
    zone_src, zone = fresh(os.path.join(out, 'zone_source')), fresh(os.path.join(out, 'zone'))
    with open(os.path.join(zone_src, 'mod.zone'), 'w', newline='\n') as f:
        f.write('>game,IW5Xenon\n>language,english\n\n// Retro Pack: the menu, and the stock damage script under '
                'its own name (the game runs it in place of its own)\n')
        f.write(''.join(f'scriptfile,{rel}\n' for rel in SCRIPTS))
    rc, text = run([linker, '--log-file', os.path.join(out, 'linker.log'), '--base-folder', assets,
                    '--asset-search-path', assets, '--source-search-path', zone_src, '--output-folder', zone, 'mod'])
    ff = os.path.join(zone, 'mod.ff')
    last = open(os.path.join(out, 'linker.log'), errors='replace').read().strip().splitlines()[-1:]
    if rc or not os.path.isfile(ff) or not last or not last[0].startswith('Finished with 0 warnings, 0 errors'):
        print(text)
        sys.exit('the Linker failed (see linker.log)')

    # 5. read mod.ff back.
    rc, listing = run([unlinker, '--list', ff])
    log(out, 'list.log', listing)
    listed = {ln.strip() for ln in listing.splitlines()}
    unpacked = fresh(os.path.join(out, 'unpacked'))
    rc2, text = run([unlinker, '-o', unpacked, ff])
    lines, ok = [], rc == 0 and rc2 == 0
    for rel in SCRIPTS:
        back = os.path.join(unpacked, rel + '.gscbin')
        if f'scriptfile, {rel}' not in listed or not os.path.isfile(back):
            lines.append(f'{rel}: NOT IN mod.ff')
            ok = False
            continue
        want = decompile(tool, os.path.join(assets, rel + '.gscbin'), os.path.join(out, 'check', 'built'))
        got = decompile(tool, back, os.path.join(out, 'check', 'modff'))
        same = got == want and (rel not in MARKERS or MARKERS[rel] in got)
        lines.append(f'{rel}: {"reads back as built" if same else "DIFFERENT"}')
        ok = ok and same
    if len([ln for ln in listed if ln.startswith('scriptfile, ')]) != len(SCRIPTS):
        lines.append('mod.ff holds other script files too')
        ok = False
    lines.append('VERIFY ' + ('OK' if ok else 'FAILED'))
    log(out, 'verify.txt', '\n'.join(lines))
    print('\n'.join(lines))
    if not ok:
        sys.exit(1)

    # 6. images.
    dds = {}
    for name in IMAGE_NAMES:
        dds[name] = iwi_to_dds(open(os.path.join(IMAGES, name + '.iwi'), 'rb').read(), name)

    # 7. console folder and memory figures.
    con = os.path.abspath(a.console)
    os.makedirs(os.path.join(con, 'images'), exist_ok=True)
    shutil.copyfile(ff, os.path.join(con, 'mod.ff'))
    for name, data in dds.items():
        open(os.path.join(con, 'images', name + '.dds'), 'wb').write(data)
    data = open(os.path.join(con, 'mod.ff'), 'rb').read()
    report = [f'mod.ff: {len(data)} bytes, SHA-256 {hashlib.sha256(data).hexdigest()}', '',
              'Script memory (compressed source + bytecode on a 32-byte boundary):']
    mods = [('retropack', {rel: script_share(open(os.path.join(unpacked, rel + '.gscbin'), 'rb').read())
                           for rel in SCRIPTS})]
    for i, other in enumerate(a.also):
        mods.append((os.path.basename(os.path.dirname(os.path.abspath(other))) or f'also{i}',
                     zone_scripts(unlinker, other, os.path.join(out, f'also{i}'))))
    grand = 0
    for mod, found in mods:
        total = 0
        report.append(f'- {mod}:')
        for rel, (comp, code, share) in sorted(found.items()):
            report.append(f'    {rel}: compressed {comp}, bytecode {code}, share {share}')
            total += share
        rounded = (total + 0xFFFF) & ~0xFFFF
        started = sum(s for rel, (_, _, s) in found.items() if rel.startswith('scripts/'))
        report.append(f'    total {total} bytes ({total / 1024:.1f} KB): {rounded // 1024} KB of the game script memory '
                      f'(each mod.ff takes it in 64 KB steps)')
        report.append(f'    started from scripts/: {started} bytes of the {MAX_SCRIPT_BYTES // 1024} KB CodXe allows a mod: '
                      f'{"fits" if started <= MAX_SCRIPT_BYTES else "TOO LARGE"}')
        grand += rounded
    if len(mods) > 1:
        report.append(f'- all of them together, in 64 KB steps: {grand // 1024} KB ({grand} bytes); compare the "bytes free" '
                      f'figure of the codxe.log map start line')
    log(out, 'memory.txt', '\n'.join(report))
    print('\n'.join(report))
    print(f'console folder: {con}')


if __name__ == '__main__':
    main()
