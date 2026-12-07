# Mechanical part of the Retro Pack Xbox 360 port, run once on the copied MW3 scripts.
# Usage: python port_menu.py <source folder of the port>
import os, re, sys

root = sys.argv[1]
FILES = ['scripts/_init_retropack.gsc', 'maps/mp/retropack/_retropack.gsc', 'maps/mp/retropack/_retropack_cfg.gsc',
         'maps/mp/retropack/_retropack_functions.gsc', 'maps/mp/retropack/_retropack_utility.gsc']
BS = '\\'

# Stock names gsc-tool 1.4.10 does not know: the TU24 scripts have them as numbers.
FIELDS = [('level.teamBased', 'level._id_26D9'), ('level.teambased', 'level._id_26D9'),
          ('level.splitScreen', 'level._id_26CC'), ('level.splitscreen', 'level._id_26CC'),
          ('level.numKills', 'level._id_2A8E'), ('level.forfeitInProgress', 'level._id_2EE5'),
          ('level.airDropCrateCollision', 'level._id_2E37'), ('.c4array', '._id_179B'),
          ('barElemBG.children', 'barElemBG._id_0592'), ('barElemBG.hidden', 'barElemBG._id_162B')]
FAR = [('_class::giveloadout', '_class::_id_2A52'), ('_class::giveLoadout', '_class::_id_2A52'),
       ('_class::setClass', '_class::_id_2AEE'), ('_class::setclass', '_class::_id_2AEE'),
       ('_damage::resetAttackerList', '_damage::_id_2D31'), ('_missions::healthRegenerated', '_missions::_id_2D61'),
       ('_emp::EMP_Use', '_emp::_id_30E0'), ('_perkstreaks::doPerkFunctions', '_perkstreaks::_id_28F5'),
       ('_killstreaks::setStreakCountToNext', '_killstreaks::_id_28ED'),
       ('_gamescore::updateTeamScore', '_gamescore::_id_26EB'),
       ('_helicopter_guard::tryUseLBSupport', '_helicopter_guard::_id_30BB'),
       ('isCACPrimaryWeapon(', 'maps' + BS + 'mp' + BS + '_utility::_id_2827(')]
# Notifies that come from the script itself (or the level), not from a player's commands: no wait is added.
SCRIPT_NOTIFIES = ('"connected"', '"spawned_player"', '"game_ended"', '"begin_killcam"', '"death"')

counts = {}


def bump(k, n=1):
    counts[k] = counts.get(k, 0) + n


for rel in FILES:
    p = os.path.join(root, rel)
    t = open(p, encoding='utf-8', newline='').read()
    nl = '\r\n' if '\r\n' in t else '\n'
    for old, new in FIELDS + FAR:
        n = t.count(old)
        if n:
            t = t.replace(old, new)
            bump(old, n)
    # isSubStr( x.guid, "bot" ): bots on the console have no "bot" in their id; Retro Pack and Bot Warfare
    # mark them in pers[] instead.
    t, n = re.subn(r'isSubStr\(\s*([\w\[\].]+?)\.guid\s*,\s*"bot"\s*\)', r'isRetroBot( \1 )', t, flags=re.I)
    bump('guid', n)
    # notifyOnPlayerCommand -> rpBind (registers each notify and command once per player).
    t, n = re.subn(r'notifyOnPlayerCommand\s*\(', 'rpBind(', t, flags=re.I)
    bump('rpBind', n)
    # A wait after every waittill on a player-command or engine notify.
    out = []
    lines = t.split(nl)
    for i, line in enumerate(lines):
        out.append(line)
        m = re.match(r'^(\s*)\w+(?:\[[^\]]*\])?\s+waittill\s*\((.*)\)\s*;\s*(//.*)?$', line)
        if not m:
            continue
        if any(s in m.group(2) for s in SCRIPT_NOTIFIES):
            continue
        prev = next((lines[j].strip() for j in range(i - 1, -1, -1) if lines[j].strip()), '')
        if re.match(r'^(if|else|for|while|foreach)\b', prev) and not prev.endswith('{') and not prev.endswith(';'):
            raise SystemExit('%s:%d: waittill is the body of a statement without braces' % (rel, i + 1))
        nxt = next((lines[j].strip() for j in range(i + 1, len(lines)) if lines[j].strip()), '')
        if nxt.startswith('wait '):
            continue
        out.append(m.group(1) + 'wait 0.05; // port: leave the player-command frame first (README, Port notes)')
        bump('wait')
    t = nl.join(out)
    open(p, 'w', encoding='utf-8', newline='').write(t)

for k in sorted(counts):
    print('%-40s %d' % (k, counts[k]))
