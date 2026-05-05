import importlib

def run_tests():
    # รายการแบบฝึกหัด: (ชื่อไฟล์/โมดูล, ชื่อฟังก์ชัน, รายการเคสทดสอบ)
    # เคสทดสอบ: ((พารามิเตอร์,), ผลลัพธ์ที่คาดหวัง)
    all_tests = [
        (
            "ex01_power_of_two", 
            "next_power_of_two", 
            [
                ((5,), 8),
                ((8,), 16),
                ((100,), 128),
                ((0,), 1)
            ]
        ),
        (
            "ex02_collatz_length", 
            "collatz_length", 
            [
                ((1,), 0),
                ((2,), 1),
                ((3,), 7),
                ((10,), 6)
            ]
        ),
        (
            "ex03_single_digit_sum", 
            "single_digit_sum", 
            [
                ((5,), 5),
                ((19,), 1),     # 1+9 = 10 -> 1+0 = 1
                ((998,), 8),    # 9+9+8 = 26 -> 2+6 = 8
                ((12345,), 6)   # 1+2+3+4+5 = 15 -> 1+5 = 6
            ]
        ),
        (
            "ex04_gcd", 
            "find_gcd", 
            [
                ((48, 18), 6),
                ((101, 10), 1),
                ((56, 42), 14),
                ((0, 5), 5),
                ((5, 0), 5)
            ]
        ),
        (
            "ex05_withdraw_until_empty", 
            "withdraw_until_empty", 
            [
                ((1000, [200, 300, 600, 100]), (500, 2)), # ถอนได้ 200, 300 (รวม 500) เหลือ 500
                ((500, [600, 100]), (500, 0)),            # ถอนไม่ได้เลย
                ((1000, [100, 100, 100]), (700, 3)),      # ถอนได้หมด
                ((0, [10]), (0, 0))
            ]
        ),
        (
            "ex06_bacteria_growth",
            "days_to_target_population",
            [
                ((10, 100), 4),   # 10->20->40->80->160 (4 วัน)
                ((50, 50), 0),    # ถึงเป้าหมายตั้งแต่วันแรก
                ((1, 1024), 10)
            ]
        ),
        (
            "ex07_is_palindrome",
            "is_palindrome",
            [
                (("racecar",), True),
                (("hello",), False),
                (("a",), True),
                (("",), True),
                (("deified",), True),
                (("madam",), True),
                (("noon",), True),
                (("kayak",), True),
                (("level",), True),
                (("rotor",), True),
                (("stats",), True),
                (("python",), False),
                (("programming",), False)
            ]
        ),
        (
            "ex08_collect_until_target", 
            "collect_until_target", 
            [
                (([1, 2, 3, 4, 5], 6), 3),      # 1+2+3 = 6 (ใช้ 3 ตัว)
                (([10, 20, 30], 50), 3),        # 10+20+30 = 60 (ใช้ 3 ตัว)
                (([5, 5], 20), -1),             # ผลรวมไม่ถึงเป้า
                (([], 10), -1),                 # ไม่มีตัวเลข
                (([100, 1, 2], 50), 1)          # ตัวแรกก็ถึงแล้ว (1 ตัว)
            ]
        ),
        (
            "ex09_first_divisible", 
            "first_divisible", 
            [
                ((10, 7), 14),
                ((15, 5), 15),
                ((100, 13), 104),
                ((0, 5), 0)
            ]
        ),
        (
            "ex10_dice_game", 
            "play_dice", 
            [
                (([3, 4, 5], 10), 12),          # 3+4+5 = 12 (ชนะ)
                (([3, 4, 1, 6], 10), 0),        # เจอ 1 (แพ้ ได้ 0)
                (([2, 2, 2], 10), 6),           # ทอยหมดแต้มรวมยังไม่ถึงเป้า (ได้ 6)
                (([6, 6, 1], 10), 12)           # 6+6=12 ถึงเป้าแล้วจบเกมก่อนเจอ 1 (ชนะ ได้ 12)
            ]
        )
    ]

    total_passed = 0
    total_exercises = len(all_tests)

    print("\n" + "="*50)
    print("🎯 Python While Loop Mastery - Test Runner")
    print("="*50 + "\n")

    for module_name, function_name, tests in all_tests:
        print(f"📌 กำลังตรวจ: {module_name}.py ...", end=" ")
        try:
            module = importlib.import_module(module_name)
            func = getattr(module, function_name)

            passed_cases = 0
            for args, expected in tests:
                try:
                    result = func(*args)
                    if result == expected:
                        passed_cases += 1
                    else:
                        print(f"\n   ❌ เคส {args} ล้มเหลว: คาดหวัง {expected} แต่ได้ {result}")
                except Exception as e:
                    print(f"\n   ⚠️ เกิดข้อผิดพลาดขณะรันเคส {args}: {e}")

            if passed_cases == len(tests):
                print("✅ ผ่าน!")
                total_passed += 1
            else:
                print(f"❌ ไม่ผ่าน ({passed_cases}/{len(tests)})")

        except ImportError:
            print("🚫 ไม่พบไฟล์ (ยังไม่ได้เริ่มทำ)")
        except AttributeError:
            print(f"🚫 ไม่พบฟังก์ชัน '{function_name}'")
        except NotImplementedError:
            print("🚧 ยังไม่ได้เริ่มเขียนโค้ด (NotImplementedError)")
        except Exception as e:
            print(f"💥 เกิดข้อผิดพลาดร้ายแรง: {e}")

    print("\n" + "="*50)
    score = (total_passed / total_exercises) * 100
    print(f"📊 สรุปผล: ผ่าน {total_passed}/{total_exercises} ข้อ ({score:.1f}%)")
    print("="*50 + "\n")

if __name__ == "__main__":
    run_tests()
