import random
import time
import json
import os

def cat_get_item(item_cat_get):
    print(f"猫 -> {item_cat_get}")
    print()
    time.sleep(1)

def cat_right(item_cat_get):
    cat_get_item(item_cat_get)
    print("蒸蚌(๑•̀ㅂ•́)و✧")
    print()
    time.sleep(1)
    print(f"猫 -> 冻干")
    print()
    time.sleep(1)

def merge_dict_file(new_dict, file_path):  # new_dict 是 dict, file_path 是 str beyond这边环境不支持 fun(type) -> type 这么写
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(new_dict, f, ensure_ascii=False, indent=2)
        return new_dict
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            file_dict = json.load(f)
            if not isinstance(file_dict, dict):
                raise ValueError(f"你的文件{file_path}里面不是dict，球球了不要改文件好吗，直接删")
    except json.JSONDecodeError:
        print(f"建议删除你的{file_path}文件,文件是空的,你小子想偷偷删除内容不删文件让程序崩溃是吧")
        exit(1)

    # 如果有新给的物品,加入file的dict,然后进行更新,如果新输入的没有旧物品,则删除
    # (tm逻辑有点蠢,这不等于直接覆盖)
    # 由于刚才太蠢了,我们只增加物品,不减少,注释掉删除的代码了
    # update = False
    # for k, v in new_dict.items():
    #     if k not in file_path:
    #         file_dict[k] = v
    #         update = True
    #
    # # for k in file_dict.keys():
    # #     if k not in new_dict:
    # #         del new_dict[k]
    # #         update = True
    #
    # if update:
    #     with open(file_path, "w", encoding="utf-8") as f:
    #         json.dump(file_dict, f, ensure_ascii=False, indent=2)
    # file_dict: dict
    return file_dict

def file_get_items(ini_list, file_path):  # 从文件中获取需要识别的物品 第一个是list, 第二个是string
    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(ini_list, f, ensure_ascii=False, indent=2)
        return ini_list
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read().rstrip()
            items = json.loads(content)
            if not isinstance(items, list):
                raise ValueError(f"你的文件{file_path}里面不是list，球球了不要改文件好吗，直接删")
            return list(dict.fromkeys(items))
    except json.JSONDecodeError:
        print(f"建议删除你的{file_path}文件,文件是空的,你小子想偷偷删除内容不删文件让程序崩溃是吧")
        exit(1)

def main():
    # 这里是cat_memory的路径,如果你不会改就放统一路径下,会改还改错建议重
    file_cat_memory = "cat_memory.txt"
    file_items = "file_items.txt"

    # 后续再从文件读取了
    while True:
        get_items = input("输入新增需要猫咪识别的物品(例如:萝卜,纸巾)\n物品要用“,”分割开: ").strip()
        if get_items:
            get_items = get_items.replace(" ，", ",").replace("，", ",")
            get_items_list = [x.strip() for x in get_items.split(",") if x.strip()]
        else:
            get_items_list = []
        if len(get_items_list) >= 2:
            break
        else:
            print()
            print("输入的数量太少了，猫猫无需分辨，不要看不起猫猫")
            print()
            continue

    # 初始化物品
    default_items = ["萝卜", "纸巾", "米老鼠"]
    items = file_get_items(default_items, file_items)
    items = list(dict.fromkeys(items + get_items_list))
    length = len(get_items_list)

    # 冻干数量 懒得设置输入了,等后续摸鱼再优化
    food = 3
    cat_memory = {}

    # 初始化学习率,等于1相当于猫猫错一次就会,后续迭代方向,将学习力作为文件输入输出,让猫猫获得提升学历的学习率
    learning_rate = 0.1
    if learning_rate > 1.0:
        print("这tm是天才,不是猫")

    # 初始化猫猫学习状态,根据文件内容先判断,如果存在文件且内容吻合才使用,否则写入
    if not os.path.exists(file_cat_memory):
        for i in range(length):
            cat_memory[items[i]] = 0.0
    cat_memory = merge_dict_file(cat_memory, file_cat_memory)
    for i in range(length):
        if get_items_list[i] not in cat_memory.keys():
            cat_memory[get_items_list[i]] = 0.0
    print("!!!!! 识别物品大挑战开始!!!!!")
    print()
    print("  猫  ")
    print(" 左爪   右爪 ")
    print()
    print(" ".join(get_items_list))

    while True:
        str_input = input("口令: ")
        try_times = length
        if str_input not in get_items_list:
            print("输入的口令不对,感觉你智商不如边牧")
            continue

        # cat_get 猫猫随机选择的,human_order 正确值
        cat_get = random.randrange(length)
        human_order = random.randrange(length)

        # 新逻辑,猫随机抽,抽到正确为止 如果在length次数都失败,会喵喵叫,然后人可以重新说口令,加入微型学习力机制
        while try_times:
            # 加入学习率机制,猫猫可能直接选中,无需瞎选,但猫比较笨,设置到最高0.6正确率
            cat_learn_try = random.random()
            if cat_learn_try <= cat_memory[str_input]:
                cat_right(str_input)
                if cat_memory[get_items_list[cat_get]] <= 0.5:
                    cat_memory[get_items_list[cat_get]] += learning_rate
                food -= 1
                break

            if get_items_list[cat_get] != str_input:
                cat_get_item(get_items_list[cat_get])
                cat_get = random.randrange(length)
                try_times -= 1
                continue
            else:
                if cat_memory[get_items_list[cat_get]] <= 0.5:
                    cat_memory[get_items_list[cat_get]] += learning_rate
                cat_right(str_input)
                food -= 1
                break

        if try_times == 0:
            print("喵呜喵呜(猫猫大脑有些过载,需要重新重复口令)")
            print()
            continue

        if food == 0:
            break

        # 可能文件io次数有点多,要将猫猫的记忆力记下来
    with open(file_cat_memory, "w", encoding="utf-8") as f:
        json.dump(cat_memory, f, ensure_ascii=False, indent=2)

    with open(file_items, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    main()
