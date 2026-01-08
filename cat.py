import random
import time
def main():
    items = ['萝卜', '纸巾', '米老鼠']
    length = len(items)
    print("!!! 猫猫识别物品大挑战 !!!")
    print()
    print("   猫    ")
    print()
    print(' '.join(items))
    food = 3
    while True:
        if food <= 0:
            break
        str = input("口令：")
        if str not in items:
            print(f"你是人也无法识别{length}个物品吗，感觉智商不如边牧")
            continue
        cat_get = random.randrange(length)
        human_order = random.randrange(length)
        if cat_get == human_order:
            print(f"猫 -> {str}")
            print()
            time.sleep(1)
            print("珍蚌")
            print()
            time.sleep(1)
            print("猫 -> 冻干")
            food -= 1
        else:
            while True:
                cat_get_wrong = random.randrange(length)
                if items[cat_get_wrong] != str:
                    print(f"猫 -> {items[cat_get_wrong]}")
                    time.sleep(1)
                    break
                else:
                    continue


if __name__ == "__main__":
    main()