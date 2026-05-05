def find_gcd(a, b):
    """
    คำอธิบาย:
    หา ห.ร.ม. (Greatest Common Divisor) ของ a และ b 
    โดยใช้อัลกอริทึมของยูคลิด (Euclidean Algorithm) ด้วย while loop
    
    แนวคิดของ Euclidean Algorithm:
    - ตราบใดที่ b ไม่เท่ากับ 0
    - ให้ a มีค่าเท่ากับ b และ b มีค่าเท่ากับ a % b
    - เมื่อ b เป็น 0 ค่า a จะเป็น ห.ร.ม.
    
    พารามิเตอร์:
    a (int): ตัวเลขที่ 1
    b (int): ตัวเลขที่ 2
    
    ผลลัพธ์:
    int: ค่า ห.ร.ม. ของ a และ b
    
    ตัวอย่าง:
    find_gcd(48, 18) -> 6
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (48, 18, 6),
        (101, 10, 1),
        (56, 42, 14),
        (5, 0, 5)
    ]
    for i, (a, b, expected) in enumerate(test_cases, 1):
        try:
            result = find_gcd(a, b)
            print(f"Test Case {i}: find_gcd({a}, {b}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
