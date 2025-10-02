import struct
import datetime as dt
import os

# ===============================
# Utils
# ===============================
def pad_str(s: str, length: int) -> bytes:
    """แปลง str → fixed length bytes"""
    data = s.encode('utf-8')[:length]
    return data + b' ' * (length - len(data))

def read_str(b: bytes) -> str:
    """แปลง fixed length bytes → str"""
    return b.decode('utf-8').rstrip()

def today_str() -> str:
    return dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# ===============================
# TEAM
# ===============================
TEAM_STRUCT = struct.Struct("<H20s4sB")  
# team_id:int16, team_name:20s, team_code:4s, big6:bool

def add_team(team_id: int, name: str, code: str, big6: bool, path="teams.dat"):
    with open(path, "ab") as f:
        f.write(TEAM_STRUCT.pack(
            team_id,
            pad_str(name, 20),
            pad_str(code, 4),
            int(big6)
        ))

def read_teams(path="teams.dat"):
    teams = []
    if not os.path.exists(path): return teams
    with open(path, "rb") as f:
        while chunk := f.read(TEAM_STRUCT.size):
            team_id, name, code, big6 = TEAM_STRUCT.unpack(chunk)
            teams.append({
                "id": team_id,
                "name": read_str(name),
                "code": read_str(code),
                "big6": bool(big6)
            })
    return teams

# ===============================
# PLAYER
# ===============================
PLAYER_STRUCT = struct.Struct("<i40s4si fHB")
# player_id:int32, name:40s, pos:4s, age:int32, price:float32,
# current_team_id:uint16, active:bool

def add_player(pid: int, name: str, pos: str, age: int, price: float, team_id: int, active=True, path="players.dat"):
    with open(path, "ab") as f:
        f.write(PLAYER_STRUCT.pack(
            pid,
            pad_str(name, 40),
            pad_str(pos, 4),
            age,
            float(price),
            team_id,
            int(active)
        ))

def read_players(path="players.dat"):
    players = []
    if not os.path.exists(path): return players
    with open(path, "rb") as f:
        while chunk := f.read(PLAYER_STRUCT.size):
            pid, name, pos, age, price, team_id, active = PLAYER_STRUCT.unpack(chunk)
            players.append({
                "id": pid,
                "name": read_str(name),
                "pos": read_str(pos),
                "age": age,
                "price": price,
                "team_id": team_id,
                "active": bool(active)
            })
    return players

def update_player(path="players.dat", pid=None, new_data=None):
    if not os.path.exists(path): return
    with open(path, "r+b") as f:
        idx = 0
        while chunk := f.read(PLAYER_STRUCT.size):
            player = PLAYER_STRUCT.unpack(chunk)
            if player[0] == pid:
                f.seek(idx * PLAYER_STRUCT.size)
                data = {
                    "id": pid,
                    "name": new_data.get("name", read_str(player[1])),
                    "pos": new_data.get("pos", read_str(player[2])),
                    "age": new_data.get("age", player[3]),
                    "price": new_data.get("price", player[4]),
                    "team_id": new_data.get("team_id", player[5]),
                    "active": int(new_data.get("active", player[6]))
                }
                f.write(PLAYER_STRUCT.pack(
                    data["id"],
                    pad_str(data["name"], 40),
                    pad_str(data["pos"], 4),
                    data["age"],
                    float(data["price"]),
                    data["team_id"],
                    data["active"]
                ))
                break
            idx += 1

# ===============================
# TRANSFER
# ===============================
TRANSFER_STRUCT = struct.Struct("<iiHHifIBB")
# transfer_id:int32, player_id:int32, from_team_id:uint16,
# to_team_id:uint16, age:int32, price:float32,
# date:int32(YYYYMMDD), status:bool, active:bool

def add_transfer(tid:int, pid:int, from_id:int, to_id:int, age:int, price:float,
                 date:int, status=True, active=True, path="transfers.dat",
                 player_file="players.dat"):
    # เขียนดีล
    with open(path, "ab") as f:
        f.write(TRANSFER_STRUCT.pack(
            tid, pid, from_id, to_id, age,
            float(price), date,
            int(status), int(active)
        ))

    # อัปเดตทีมของผู้เล่น -> current_team_id = to_id
    if os.path.exists(player_file):
        with open(player_file, "r+b") as pf:
            idx = 0
            while chunk := pf.read(PLAYER_STRUCT.size):
                rec = PLAYER_STRUCT.unpack(chunk)
                if rec[0] == pid:
                    # rec = (id, name, pos, age, price, team_id, active)
                    updated = (
                        rec[0],                           # id
                        rec[1],                           # name (bytes)
                        rec[2],                           # pos (bytes)
                        rec[3],                           # age
                        rec[4],                           # price
                        to_id,                            # <-- team ใหม่
                        rec[6],                           # active
                    )
                    pf.seek(idx * PLAYER_STRUCT.size)
                    pf.write(PLAYER_STRUCT.pack(*updated))
                    break
                idx += 1


def read_transfers(path="transfers.dat"):
    transfers = []
    if not os.path.exists(path): return transfers
    with open(path, "rb") as f:
        while chunk := f.read(TRANSFER_STRUCT.size):
            tid, pid, from_id, to_id, age, price, date, status, active = TRANSFER_STRUCT.unpack(chunk)
            transfers.append({
                "id": tid,
                "player_id": pid,
                "from": from_id,
                "to": to_id,
                "age": age,
                "price": price,
                "date": date,
                "status": bool(status),
                "active": bool(active)
            })
    return transfers

# ===============================
# REPORT
# ===============================
def generate_report(team_file="teams.dat", player_file="players.dat", transfer_file="transfers.dat", report_file="summary.txt"):
    teams = read_teams(team_file)
    players = read_players(player_file)
    transfers = read_transfers(transfer_file)

    with open(report_file, "w", encoding="utf-8") as f:
        f.write("Big 6 Transfer Market - (Summary Report)\n")
        f.write(f"Generated at : {today_str()}\n")
        f.write("App version  : 1.0\n")
        f.write("Endianness   : Little-Endian\n")
        f.write("Encoding     : UTF-8 (Fixed-Length)\n\n")

        f.write("+----------------+\n| Transfer Table |\n+----------------+\n")
        for t in transfers:
            f.write(f"TID={t['id']} Player={t['player_id']} From={t['from']} To={t['to']} Fee={t['price']} Status={t['status']} Active={t['active']}\n")

        active_players = [p for p in players if p["active"]]
        values = [p["price"] for p in active_players]

        f.write("\nSummary (Active Player)\n")
        f.write(f"- Total Player   : {len(players)}\n")
        f.write(f"- Active Players : {len(active_players)}\n")
        f.write(f"- Deleted Player : {len(players)-len(active_players)}\n")
        if values:
            f.write(f"- Average ValueM : {sum(values)/len(values):.1f}\n")
            f.write(f"- Max ValueM     : {max(values)}\n")
            f.write(f"- Min ValueM     : {min(values)}\n")

        active_transfers = [t for t in transfers if t["active"]]
        fees = [t["price"] for t in active_transfers]
        f.write("\nTransfer (Active Only)\n")
        f.write(f"- Total Transfer : {len(active_transfers)}\n")
        if fees:
            f.write(f"- Highest Fee    : {max(fees)}\n")
            f.write(f"- Lowest Fee     : {min(fees)}\n")
            f.write(f"- Average Fee    : {sum(fees)/len(fees):.1f}\n")
            
def main_menu():
    while True:
        print("\n================ BIG 6 TRANSFER MARKET ================")
        print("1) Add Player")
        print("2) Update Player")
        print("3) Delete Player")
        print("4) View Players")
        print("5) Add Transfer")
        print("6) View Transfers")
        print("7) Generate Report")
        print("0) Exit")
        print("=======================================================")

        choice = input("เลือกเมนู: ").strip()

        if choice == "1":
            pid = int(input("Player ID: "))
            name = input("Name: ")
            pos = input("Position (FW/MF/DF/GK): ")
            age = int(input("Age: "))
            price = float(input("Price Buy (ล้าน): "))
            team_id = int(input("Team ID (1-6 หรือ 99=OTH): "))
            add_player(pid, name, pos, age, price, team_id, active=True)
            print("✔ เพิ่ม Player สำเร็จ")

        elif choice == "2":
            pid = int(input("Player ID ที่จะแก้ไข: "))
            new_name = input("Name ใหม่ (Enter = คงเดิม): ")
            new_pos = input("Position ใหม่ (Enter = คงเดิม): ")
            new_age = input("Age ใหม่ (Enter = คงเดิม): ")
            new_price = input("Price ใหม่ (Enter = คงเดิม): ")
            new_team = input("Team ID ใหม่ (Enter = คงเดิม): ")

            new_data = {}
            if new_name: new_data["name"] = new_name
            if new_pos: new_data["pos"] = new_pos
            if new_age: new_data["age"] = int(new_age)
            if new_price: new_data["price"] = float(new_price)
            if new_team: new_data["team_id"] = int(new_team)

            update_player(pid=pid, new_data=new_data)
            print("✔ แก้ไข Player สำเร็จ")

        elif choice == "3":
            pid = int(input("Player ID ที่จะลบ: ").strip())
            plist = read_players()
            target = next((p for p in plist if p["id"] == pid), None)
            if not target:
                print("❌ ไม่พบ Player ID นี้")
            elif not target["active"]:
                print("ℹ ผู้เล่นนี้ถูกลบอยู่แล้ว (inactive)")
            else:
                confirm = input(f"ยืนยันลบ {target['name']} (ID {pid}) ? [y/N]: ").strip().lower()
                if confirm == "y":
                    update_player(pid=pid, new_data={"active": False})
                    print("✔ ลบ Player (Soft Delete)")
                else:
                    print("ยกเลิกการลบ")

        elif choice == "4":
            players = read_players()
            print("\nID   Name                 Pos Age Price  Team Active")
            print("------------------------------------------------------")
            for p in players:
                print(f"{p['id']:<4} {p['name']:<22} {p['pos']:<3} {p['age']:<3} {p['price']:<7.2f} {p['team_id']:<4} {p['active']}")

        elif choice == "5":
            tid = int(input("Transfer ID: "))
            pid = int(input("Player ID: "))
            from_id = int(input("From Team ID: "))
            to_id = int(input("To Team ID: "))
            age = int(input("Age ตอนขาย: "))
            price = float(input("Fee (ล้าน): "))
            date = int(input("Date (YYYYMMDD): "))
            add_transfer(tid, pid, from_id, to_id, age, price, date, status=True, active=True)
            print("✔ เพิ่ม Transfer สำเร็จ")

        elif choice == "6":
            transfers = read_transfers()
            print("\nID    Player    From → To   Fee   Status Active Date")
            print("---------------------------------------------------------")
            for t in transfers:
                print(f"{t['id']:<5} {t['player_id']:<7} {t['from']}→{t['to']} {t['price']:<6} {t['status']} {t['active']} {t['date']}")

        elif choice == "7":
            generate_report()
            print("✔ สร้างรายงาน summary.txt สำเร็จ")

        elif choice == "0":
            print("👋 ออกโปรแกรมเรียบร้อย")
            break
        else:
            print("❌ เมนูไม่ถูกต้อง ลองใหม่อีกครั้ง")


if __name__ == "__main__":
    main_menu()
