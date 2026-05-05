def withdraw_until_empty(balance, withdrawals):
    """
    คำอธิบาย:
    จำลองการถอนเงินจากบัญชี โดยมี `balance` เป็นยอดเงินเริ่มต้น และ `withdrawals` 
    เป็นลิสต์ของจำนวนเงินที่ต้องการถอนตามลำดับ
    ให้ทำการถอนเงิน (ลด balance) ไปเรื่อยๆ ตราบใดที่ยอดเงินคงเหลือยัง "พอ" ให้ถอนรายการต่อไป 
    และยังทำรายการไม่หมด
    
    พารามิเตอร์:
    balance (int): ยอดเงินเริ่มต้น
    withdrawals (list of int): รายการถอนเงินตามลำดับ
    
    ผลลัพธ์:
    tuple: (ยอดเงินคงเหลือ, จำนวนครั้งที่ถอนสำเร็จ)
    
    ตัวอย่าง:
    withdraw_until_empty(1000, [200, 300, 600, 100]) -> (500, 2)
    (คำอธิบาย: ถอน 200 เหลือ 800 -> ถอน 300 เหลือ 500 -> ถอน 600 ไม่ได้เพราะเงินไม่พอ จึงหยุดถอน)
    """
    # --- เริ่มเขียนโค้ดด้านล่างนี้ ---
    raise NotImplementedError("ลบไลน์นี้แล้วเขียนโค้ดของคุณที่นี่")
    # --- สิ้นสุดการเขียนโค้ด ---

if __name__ == "__main__":
    test_cases = [
        (1000, [200, 300, 600, 100], (500, 2)),
        (500, [600, 100], (500, 0)),
        (1000, [100, 100, 100], (700, 3)),
        (0, [10], (0, 0))
    ]
    for i, (bal, wds, expected) in enumerate(test_cases, 1):
        try:
            result = withdraw_until_empty(bal, wds)
            print(f"Test Case {i}: withdraw_until_empty({bal}, {wds}) = {result} (คาดหวัง: {expected})")
        except NotImplementedError:
            print(f"Test Case {i}: 🚧 ยังไม่ได้เขียนโค้ด")
        except Exception as e:
            print(f"Test Case {i}: 💥 เกิดข้อผิดพลาด: {e}")
