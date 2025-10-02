import os
import struct
from datetime import datetime

# ---------- Config ----------
PLAYERS_FILE = 'players.bin'
INDEX_FILE   = 'index.bin'
AUDIT_FILE   = 'audit.bin'
REPORT_FILE  = 'report.txt'

FMT_PLAYER = '<I30s8s10sBf?6x'   # 64 bytes
FMT_INDEX  = '<IQ?3x'            # 16 bytes
FMT_AUDIT  = '<I10s19s15s'       # 48 bytes

PLAYER_SIZE = struct.calcsize(FMT_PLAYER)
INDEX_SIZE  = struct.calcsize(FMT_INDEX)
AUDIT_SIZE  = struct.calcsize(FMT_AUDIT)

BIG6 = {'Arsenal','Chelsea','Liverpool','ManCity','ManUnited','Tottenham'}

# ---------- Helpers ----------
def _fix_bytes(text: str, size: int) -> bytes:
    b = (text or '').encode('utf-8')[:size]
    return b + (b'\x00' * (size - len(b)))

def pack_player(player_id:int, name:str, pos:str, club:str, age:int, value_m:float, is_active:bool=True) -> bytes:
    return struct.pack(
        FMT_PLAYER,
        player_id,
        _fix_bytes(name,30),
        _fix_bytes(pos,8),
        _fix_bytes(club,10),
        age,
        float(value_m),
        bool(is_active)
    )

def unpack_player(blob: bytes) -> dict:
    pid, name, pos, club, age, val, active = struct.unpack(FMT_PLAYER, blob)
    return {
        'player_id': pid,
        'name': name.split(b'\x00',1)[0].decode('utf-8','ignore'),
        'position': pos.split(b'\x00',1)[0].decode('utf-8','ignore'),
        'club': club.split(b'\'\x00',1)[0].decode('utf-8','ignore') if False else club.split(b'\x00',1)[0].decode('utf-8','ignore'),
        'age': age,
        'value_m': val,
        'is_active': active
    }

def pack_index(player_id:int, offset:int, is_active:bool) -> bytes:
    return struct.pack(FMT_INDEX, player_id, int(offset), bool(is_active))

def unpack_index(blob: bytes) -> tuple:
    pid, off, active = struct.unpack(FMT_INDEX, blob)
    return pid, off, active

def pack_audit(player_id:int, action:str, actor:str='cli') -> bytes:
    ts = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    return struct.pack(FMT_AUDIT, player_id, _fix_bytes(action,10), _fix_bytes(ts,19), _fix_bytes(actor,15))

def append_audit(player_id:int, action:str):
    with open(AUDIT_FILE, 'ab') as f:
        f.write(pack_audit(player_id, action))

def iter_players():
    """Yield (offset, record_dict) for each physical record in players.bin"""
    if not os.path.exists(PLAYERS_FILE):
        return
    with open(PLAYERS_FILE, 'rb') as f:
        while True:
            off = f.tell()
            blob = f.read(PLAYER_SIZE)
            if len(blob) < PLAYER_SIZE:
                break
            yield off, unpack_player(blob)

def rebuild_index():
    """Rewrite index.bin from players.bin scan; return in-memory dict index."""
    index = {}
    with open(INDEX_FILE, 'wb') as idx:
        for off, rec in iter_players():
            index[rec['player_id']] = (off, rec['is_active'])
            idx.write(pack_index(rec['player_id'], off, rec['is_active']))
    return index

def load_index():
    """Load index.bin to dict; if missing, build it."""
    index = {}
    if not os.path.exists(INDEX_FILE):
        return rebuild_index()
    with open(INDEX_FILE, 'rb') as f:
        while True:
            blob = f.read(INDEX_SIZE)
            if len(blob) < INDEX_SIZE:
                break
            pid, off, active = unpack_index(blob)
            index[pid] = (off, active)
    return index

def update_index_entry(player_id:int, offset:int, is_active:bool):
    """Append an index entry (log style); simplest approach."""
    with open(INDEX_FILE, 'ab') as idx:
        idx.write(pack_index(player_id, offset, is_active))

# ---------- CRUD ----------
def add_player():
    try:
        pid = int(input('Player ID (int, unique): ').strip())
        name = input('Name (<=30 chars): ').strip()
        pos  = input('Position (e.g., GK/CB/CMF/CF): ').strip().upper()
        club = input('Club (Big6 only): ').strip()
        if club not in BIG6:
            print('Club must be one of:', ', '.join(sorted(BIG6))); return
        age  = int(input('Age (0-100): ').strip())
        val  = float(input('Value (million €): ').strip())
    except Exception as e:
        print('Invalid input:', e); return

    # Check duplicate by ID
    idx = load_index()
    if pid in idx and idx[pid][1]:  # exists and active
        print('Duplicate player_id'); return

    data = pack_player(pid, name, pos, club, age, val, True)
    with open(PLAYERS_FILE, 'ab') as f:
        off = f.tell()
        f.write(data)

    update_index_entry(pid, off, True)
    append_audit(pid, 'ADD')
    print('Added.')

def view_menu():
    print('\nView Menu:')
    print(' 1) View one by ID')
    print(' 2) View all (active)')
    print(' 3) Filter by Club')
    print(' 4) Summary stats')
    ch = input('Select: ').strip()
    idx = load_index()

    if ch == '1':
        try: pid = int(input('ID: ').strip())
        except: print('Invalid'); return
        if pid not in idx: print('Not found'); return
        off, active = idx[pid]
        with open(PLAYERS_FILE, 'rb') as f:
            f.seek(off)
            rec = unpack_player(f.read(PLAYER_SIZE))
        print(rec)
        append_audit(pid, 'VIEW')

    elif ch == '2':
        count=0
        for off, rec in iter_players():
            if rec['is_active']:
                print(rec); count+=1
        print(f'Active records: {count}')

    elif ch == '3':
        club = input('Club: ').strip()
        count=0
        for _, rec in iter_players():
            if rec['is_active'] and rec['club'] == club:
                print(rec); count+=1
        print(f'Active in {club}: {count}')

    elif ch == '4':
        active = deleted = 0
        for _, rec in iter_players():
            if rec['is_active']: active += 1
            else: deleted += 1
        print({'active':active, 'deleted':deleted, 'total':active+deleted})

def update_player():
    try: pid = int(input('ID to update: ').strip())
    except: print('Invalid'); return

    idx = load_index()
    if pid not in idx:
        print('Not found'); return
    off, active = idx[pid]
    if not active:
        print('Record is deleted.'); return

    # Load current record
    with open(PLAYERS_FILE, 'r+b') as f:
        f.seek(off)
        cur = unpack_player(f.read(PLAYER_SIZE))

        print('Updatable fields: name/position/club/age/value_m')
        field = input('Field: ').strip()
        newv  = input('New value: ').strip()

        if field == 'name':
            cur['name'] = newv
        elif field == 'position':
            cur['position'] = newv.upper()
        elif field == 'club':
            if newv not in BIG6:
                print('Club must be Big6'); return
            cur['club'] = newv
        elif field == 'age':
            cur['age'] = int(newv)
        elif field == 'value_m':
            cur['value_m'] = float(newv)
        else:
            print('Unknown field'); return

        # Write back
        f.seek(off)
        f.write(pack_player(cur['player_id'], cur['name'], cur['position'], cur['club'], cur['age'], cur['value_m'], True))

    update_index_entry(pid, off, True)  # log index update
    append_audit(pid, 'UPDATE')
    print('Updated.')

def delete_player():
    try: pid = int(input('ID to delete: ').strip())
    except: print('Invalid'); return

    idx = load_index()
    if pid not in idx:
        print('Not found'); return
    off, active = idx[pid]
    if not active:
        print('Already deleted'); return

    # Soft delete: flip is_active to False
    with open(PLAYERS_FILE, 'r+b') as f:
        f.seek(off)
        cur = unpack_player(f.read(PLAYER_SIZE))
        cur['is_active'] = False
        f.seek(off)
        f.write(pack_player(cur['player_id'], cur['name'], cur['position'], cur['club'], cur['age'], cur['value_m'], False))

    update_index_entry(pid, off, False)
    append_audit(pid, 'DELETE')
    print('Deleted (soft).')

# ---------- Report ----------
def generate_report():
    # scan players
    active = deleted = 0
    holes = 0  # ช่องว่าง: ระเบียนที่ถูกลบ (soft) นับรวมเป็นช่องว่าง
    for _, rec in iter_players():
        if rec['is_active']:
            active += 1
        else:
            deleted += 1
            holes += 1
    total = active + deleted

    # last N audit entries
    last_logs = []
    if os.path.exists(AUDIT_FILE):
        size = os.path.getsize(AUDIT_FILE)
        n = min(10, size // AUDIT_SIZE)
        # อ่านท้ายไฟล์ n ระเบียน
        with open(AUDIT_FILE, 'rb') as f:
            f.seek(max(0, size - n * AUDIT_SIZE))
            for _ in range(n):
                blob = f.read(AUDIT_SIZE)
                if len(blob) < AUDIT_SIZE: break
                pid, act, ts, who = struct.unpack(FMT_AUDIT, blob)
                last_logs.append({
                    'player_id': pid,
                    'action': act.split(b'\x00',1)[0].decode(),
                    'timestamp': ts.split(b'\x00',1)[0].decode(),
                    'actor': who.split(b'\x00',1)[0].decode()
                })

    with open(REPORT_FILE, 'w', encoding='utf-8') as r:
        r.write('=== Transfer Market (Big 6) Report ===\n')
        r.write(f'Date: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
        r.write(f'Players file: {PLAYERS_FILE} (record size {PLAYER_SIZE} bytes)\n')
        r.write(f'Index file:   {INDEX_FILE} (record size {INDEX_SIZE} bytes)\n')
        r.write(f'Audit file:   {AUDIT_FILE} (record size {AUDIT_SIZE} bytes)\n')
        r.write('\n-- Summary --\n')
        r.write(f'Active: {active}\nDeleted: {deleted}\nTotal:  {total}\nHoles:  {holes}\n')
        r.write('\n-- Recent Activity --\n')
        for log in last_logs:
            r.write(f"{log['timestamp']} | {log['action']:<6} | ID={log['player_id']} | by {log['actor']}\n")

    print('Report generated ->', REPORT_FILE)

# ---------- Main Menu ----------
def main_menu():
    # สแกน players.bin และ rebuild index.bin รอบแรกเสมอเพื่อความสอดคล้อง
    rebuild_index()
    while True:
        print('\n1) Add\n2) Update\n3) Delete\n4) View\n5) Generate Report (.txt)\n0) Exit')
        ch = input('Select: ').strip()
        if ch == '1': add_player()
        elif ch == '2': update_player()
        elif ch == '3': delete_player()
        elif ch == '4': view_menu()
        elif ch == '5': generate_report()
        elif ch == '0':
            # ปิดโปรแกรมอย่างปลอดภัย: sync + สร้างรายงานอัตโนมัติ (ถ้าต้องการ)
            generate_report()
            print('Bye.')
            break
        else:
            print('Invalid menu.')

if __name__ == '__main__':
    # สร้างไฟล์เปล่าหากยังไม่มี (optional)
    for p in (PLAYERS_FILE, INDEX_FILE, AUDIT_FILE):
        if not os.path.exists(p):
            open(p, 'ab').close()
    main_menu()
