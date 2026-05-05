def days_to_target_population(initial, target):
    """
    คำอธิบาย:
    แบคทีเรียจะเพิ่มจำนวนประชากรเป็น 2 เท่าในทุกๆ 1 วัน
    ให้คำนวณหาจำนวนวันที่แบคทีเรียจะมีประชากรตั้งแต่ `target` ขึ้นไป 
    โดยใช้ while loop
    
    พารามิเตอร์:
    initial (int): จำนวนประชากรเริ่มต้น
    target (int): จำนวนประชากรเป้าหมาย
    
    ผลลัพธ์:
    int: จำนวนวันที่ต้องใช้
    
    ตัวอย่าง:
    days_to_target_population(10, 100) -> 4
    (คำอธิบาย: วันที่ 1=20, วันที่ 2=40, วันที่ 3=80, วันที่ 4=160 (เกินเป้าหมายในวันที่ 4))
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (10, 100, 4),
        (50, 50, 0),
        (1, 1024, 10),
        (10, 10, 0)
    ]
    for i, (init, target, expected) in enumerate(test_cases, 1):
        try:
            result = days_to_target_population(init, target)
            print(f"Test Case {i}: days_to_target_population({init}, {target}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
