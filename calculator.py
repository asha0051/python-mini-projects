import os
import math

# โหลดประวัติ 

history = []
if os.path.exists("history.txt"):
    with open("history.txt", "r", encoding="utf-8") as f:
        for line in f:
            history.append(line.strip())

def save_history(text):
    with open("history.txt", "a", encoding="utf-8") as f:
        f.write(text + "\n")

def clear_screen():
    os.system("cls" if os.name == "nt" else "clear")

ans = 0
memory = 0

# โปรแกรมหลัก 

while True:
    clear_screen()
    print("CALCULATOR LEVEL 999")
    print("ANS =", ans, "| MEMORY =", memory)
    print()
    print("+  บวก")
    print("-  ลบ")
    print("*  คูณ")
    print("/  หาร")
    print("%  หารเอาเศษ")
    print("^  ยกกำลัง")
    print("s  sqrt รากที่สอง")
    print("sin  cos  tan")
    print("log  ln")
    print("quad  แก้สมการกำลังสอง")
    print("prime ตรวจจำนวนเฉพาะ")
    print()
    print("M+  เพิ่มค่าเข้า Memory")
    print("M-  ลบค่าออก Memory")
    print("MR  เรียก Memory")
    print("MC  ล้าง Memory")
    print()
    print("h  ดูประวัติ")
    print("u  undo ล่าสุด")
    print("c  ล้างประวัติ")
    print("q  ออก")
    print()

    op = input("เลือกคำสั่ง: ").lower()

    # ออกจากโปรแกรม 
    if op == "q":
        print("ขอบคุณที่ใช้งาน by sj.")
        break

    # ดูประวัติ 
    if op == "h":
        print("\n===== HISTORY =====")
        if not history:
            print("ยังไม่มีประวัติ")
        else:
            for item in history:
                print(item)
        input("\nกด Enter เพื่อกลับ...")
        continue

    #  ล้างประวัติ 
    if op == "c":
        history.clear()
        open("history.txt", "w").close()
        print("ล้างประวัติแล้ว")
        input("กด Enter...")
        continue

    # Undo 
    if op == "u":
        if history:
            history.pop()
            with open("history.txt", "w", encoding="utf-8") as f:
                for item in history:
                    f.write(item + "\n")
            print("Undo สำเร็จ")
        else:
            print("ไม่มีอะไรให้ undo")
        input("กด Enter...")
        continue

    #  Memory 
    if op == "m+":
        memory += ans
        print("เพิ่มเข้า Memory แล้ว")
        input("Enter...")
        continue

    if op == "m-":
        memory -= ans
        print("ลบจาก Memory แล้ว")
        input("Enter...")
        continue

    if op == "mr":
        print("Memory =", memory)
        ans = memory
        input("Enter...")
        continue

    if op == "mc":
        memory = 0
        print("Memory ถูกล้างแล้ว")
        input("Enter...")
        continue

    #  sqrt 
    if op == "s":
        try:
            num = float(input("ใส่เลข: "))
            result = math.sqrt(num)
            text = f"√{num} = {result}"
        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    # sin cos tan 
    elif op in ["sin", "cos", "tan"]:
        try:
            deg = float(input("ใส่มุม (องศา): "))
            rad = math.radians(deg)

            if op == "sin":
                result = math.sin(rad)
            elif op == "cos":
                result = math.cos(rad)
            else:
                result = math.tan(rad)

            text = f"{op}({deg}) = {result}"
        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    # log ln 
    elif op in ["log", "ln"]:
        try:
            num = float(input("ใส่เลข: "))
            if op == "log":
                result = math.log10(num)
            else:
                result = math.log(num)

            text = f"{op}({num}) = {result}"
        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    # Quadratic Solver 
    elif op == "quad":
        try:
            a = float(input("ใส่ค่า a: "))
            b = float(input("ใส่ค่า b: "))
            c = float(input("ใส่ค่า c: "))

            if a == 0:
                print("ค่า a ห้ามเป็น 0")
                input("Enter...")
                continue

            d = b**2 - 4*a*c

            if d < 0:
                result = "ไม่มีคำตอบในจำนวนจริง"
                text = f"{a}x² + {b}x + {c} = 0 → ไม่มีคำตอบจริง"
            elif d == 0:
                x = -b / (2*a)
                result = x
                text = f"{a}x² + {b}x + {c} = 0 → x = {x}"
            else:
                x1 = (-b + math.sqrt(d)) / (2*a)
                x2 = (-b - math.sqrt(d)) / (2*a)
                result = (x1, x2)
                text = f"{a}x² + {b}x + {c} = 0 → x1 = {x1}, x2 = {x2}"

        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    # Prime Checker 
    elif op == "prime":
        try:
            num = int(input("ใส่จำนวนเต็ม: "))

            if num < 2:
                result = "ไม่ใช่จำนวนเฉพาะ"
            else:
                is_prime = True
                for i in range(2, int(math.sqrt(num)) + 1):
                    if num % i == 0:
                        is_prime = False
                        break

                result = "เป็นจำนวนเฉพาะ" if is_prime else "ไม่ใช่จำนวนเฉพาะ"

            text = f"{num} → {result}"

        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    # คำนวณปกติ 
    elif op in ["+", "-", "*", "/", "%", "^"]:
        try:
            n1 = input("เลขตัวแรก (พิมพ์ ans ได้): ")
            n1 = ans if n1.lower() == "ans" else float(n1)
            n2 = float(input("เลขตัวที่สอง: "))

            if op == "+":
                result = n1 + n2
            elif op == "-":
                result = n1 - n2
            elif op == "*":
                result = n1 * n2
            elif op == "/":
                if n2 == 0:
                    print("ห้ามหารด้วย 0")
                    input("Enter...")
                    continue
                result = n1 / n2
            elif op == "%":
                result = n1 % n2
            elif op == "^":
                result = n1 ** n2

            text = f"{n1} {op} {n2} = {result}"

        except:
            print("ข้อมูลผิดพลาด")
            input("Enter...")
            continue

    else:
        print("คำสั่งไม่ถูกต้อง")
        input("Enter...")
        continue

    # แสดงผล + บันทึก 
    print("ผลลัพธ์ =", result)
    history.append(text)
    save_history(text)
    ans = result

    input("กด Enter เพื่อกลับเมนู...")