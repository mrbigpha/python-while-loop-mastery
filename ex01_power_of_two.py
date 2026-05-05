def next_power_of_two(n):
    """
    คำอธิบาย:
    หาเลขยกกำลังของ 2 (1, 2, 4, 8, 16, ...) ตัวแรกที่มีค่ามากกว่า `n`
    โดยใช้ while loop
    
    พารามิเตอร์:
    n (int): ตัวเลขเป้าหมาย
    
    ผลลัพธ์:
    int: เลขยกกำลังของ 2 ที่มากกว่า n
    
    ตัวอย่าง:
    next_power_of_two(5) -> 8  (เพราะ 1, 2, 4 น้อยกว่า 5)
    next_power_of_two(8) -> 16 (เพราะต้อง "มากกว่า" ไม่ใช่เท่ากับ)
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (5, 8),
        (8, 16),
        (100, 128),
        (0, 1)
    ]
    for i, (n, expected) in enumerate(test_cases, 1):
        try:
            result = next_power_of_two(n)
            print(f"Test Case {i}: next_power_of_two({n}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
