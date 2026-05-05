def is_palindrome(text):
    """
    คำอธิบาย:
    ตรวจสอบว่าข้อความที่ให้มาเป็น Palindrome หรือไม่ (อ่านจากซ้ายไปขวา หรือขวาไปซ้ายก็เหมือนกัน)
    โดยใช้ while loop พร้อมกับเทคนิค Two Pointers (ตัวชี้ตำแหน่งซ้ายและขวา)
    เลื่อนตัวชี้เข้าหากันไปเรื่อยๆ เพื่อเปรียบเทียบตัวอักษร
    
    พารามิเตอร์:
    text (str): ข้อความที่ต้องการตรวจสอบ
    
    ผลลัพธ์:
    bool: True ถ้าเป็น Palindrome, False ถ้าไม่ใช่
    
    ตัวอย่าง:
    is_palindrome("racecar") -> True
    is_palindrome("hello") -> False
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        ("racecar", True),
        ("hello", False),
        ("madam", True),
        ("python", False)
    ]
    for i, (text, expected) in enumerate(test_cases, 1):
        try:
            result = is_palindrome(text)
            print(f"Test Case {i}: is_palindrome('{text}') = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
