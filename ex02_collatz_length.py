def collatz_length(n):
    """
    คำอธิบาย:
    หาความยาวของลำดับ Collatz โดยนับจำนวนรอบว่าต้องทำกี่ครั้ง n จึงจะกลายเป็น 1
    กฎของ Collatz:
    - ถ้า n เป็นเลขคู่: n = n // 2
    - ถ้า n เป็นเลขคี่: n = 3 * n + 1
    ทำซ้ำไปเรื่อยๆ จนกว่า n จะเท่ากับ 1
    
    พารามิเตอร์:
    n (int): ตัวเลขเริ่มต้น (n >= 1)
    
    ผลลัพธ์:
    int: จำนวนรอบที่ใช้จนกว่า n จะเป็น 1 (ถ้า n เริ่มต้นเป็น 1 ให้ตอบ 0)
    
    ตัวอย่าง:
    collatz_length(3) -> 7 (ลำดับ3  : 10 -> 5 -> 16 -> 8 -> 4 -> 2 -> 1)
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (3, 7),
        (1, 0),
        (2, 1),
        (10, 6)
    ]
    for i, (n, expected) in enumerate(test_cases, 1):
        try:
            result = collatz_length(n)
            print(f"Test Case {i}: collatz_length({n}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
