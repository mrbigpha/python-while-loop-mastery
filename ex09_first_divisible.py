def first_divisible(start, divisor):
    """
    คำอธิบาย:
    หาจำนวนเต็มตัวแรกที่มีค่าตั้งแต่ `start` เป็นต้นไป ที่สามารถหารด้วย `divisor` ได้ลงตัว
    ให้ใช้ while loop ในการเพิ่มค่าไปทีละ 1 จนกว่าจะเจอ
    
    พารามิเตอร์:
    start (int): จุดเริ่มต้นของการค้นหา
    divisor (int): ตัวหาร
    
    ผลลัพธ์:
    int: ตัวเลขแรกที่หารด้วย divisor ลงตัว
    
    ตัวอย่าง:
    first_divisible(10, 7) -> 14
    (คำอธิบาย: 10 หาร 7 ไม่ลง, 11 ไม่ลง, 12 ไม่ลง, 13 ไม่ลง, 14 หาร 7 ลงตัว)
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (10, 7, 14),
        (15, 5, 15),
        (100, 13, 104),
        (0, 5, 0)
    ]
    for i, (start, divisor, expected) in enumerate(test_cases, 1):
        try:
            result = first_divisible(start, divisor)
            print(f"Test Case {i}: first_divisible({start}, {divisor}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
