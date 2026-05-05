def single_digit_sum(n):
    """
    คำอธิบาย:
    นำเลขโดดทุกหลักของ n มาบวกกันไปเรื่อยๆ จนกว่าผลลัพธ์ที่ได้จะเป็นเลขหลักเดียว (น้อยกว่า 10)
    
    พารามิเตอร์:
    n (int): ตัวเลขเริ่มต้นที่เป็นจำนวนบวก โดยค่านี้จะมีค่าตั้งแต่ 0 ถึง 1,000,000
    
    ผลลัพธ์:
    int: ผลรวมที่เป็นเลขหลักเดียว
    
    ตัวอย่าง:
    single_digit_sum(998) -> 8 
    (คำอธิบาย: 9+9+8 = 26 -> 2+6 = 8)
    
    คำใบ้: สามารถแปลงเลขเป็น string เพื่อดึงทีละหลัก หรือใช้ % 10 และ // 10 เพื่อดึงทีละหลัก
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (998, 8),
        (5, 5),
        (19, 1),
        (12345, 6)
    ]
    for i, (n, expected) in enumerate(test_cases, 1):
        try:
            result = single_digit_sum(n)
            print(f"Test Case {i}: single_digit_sum({n}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
