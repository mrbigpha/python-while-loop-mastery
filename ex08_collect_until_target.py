def collect_until_target(numbers, target):
    """
    คำอธิบาย:
    นำตัวเลขจากลิสต์ `numbers` มาบวกสะสมทีละตัวจากซ้ายไปขวาเรื่อยๆ 
    จนกว่าผลรวมจะมากกว่าหรือเท่ากับ `target`
    ให้คืนค่าจำนวนตัวเลขที่ถูกนำมาบวก ถ้าผลรวมของทั้งลิสต์ยังไม่ถึงเป้าหมาย ให้คืนค่า -1
    
    พารามิเตอร์:
    numbers (list of int): ลิสต์ของตัวเลข
    target (int): ผลรวมเป้าหมาย
    
    ผลลัพธ์:
    int: จำนวนตัวเลขที่ต้องใช้บวกกัน หรือ -1 ถ้าไม่ถึงเป้า
    
    ตัวอย่าง:
    collect_until_target([1, 2, 3, 4, 5], 6) -> 3 
    (คำอธิบาย: 1+2+3 = 6 ซึ่งถึงเป้าหมายพอดี โดยใช้ตัวเลข 3 ตัว)
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5], 6, 3),
        ([10, 20, 30], 50, 3),
        ([5, 5], 20, -1),
        ([100], 50, 1)
    ]
    for i, (nums, target, expected) in enumerate(test_cases, 1):
        try:
            result = collect_until_target(nums, target)
            print(f"Test Case {i}: collect_until_target({nums}, {target}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
