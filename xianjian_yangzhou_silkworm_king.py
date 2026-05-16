# 1. 确保当前焦点在烧肉！
# 2. 确保烧肉左边是酒！

import time
import pydirectinput as pyautogui


def show_status(loop_num, action):
    print(f"\r[第 {loop_num} 次] 当前操作: {action:<35}", end="", flush=True)


def hit(key, loop_num, action_desc, wait=0.25):
    show_status(loop_num, action_desc)
    pyautogui.keyDown(key)
    time.sleep(0.05)
    pyautogui.keyUp(key)
    time.sleep(wait)


# 开局菜单提示
print("========================================")
print("重要！！！使用脚本前存档，出错会损毁材料！！！！")
print("重要！！！第一次进入炼化选择材料界面必须自己手动按一下空格！")
print("新仙剑扬州金蚕王合成脚本，请选择功能：")
print("1 通过 烧肉+ 2x酒 合成 玉菩提")
print("2 通过 5x玉菩提 合成 金蚕王")
print("========================================")
choice = input("请输入选项（1 或 2）并按回车: ").strip()


if choice == "1":

    TOTAL_LOOPS = int(input("请输入需要合成玉菩提的个数: ").strip())
    
    print("\n已选择功能 1，脚本已启动，请在 3 秒内切换回游戏窗口...")
    time.sleep(3)


    for i in range(1, TOTAL_LOOPS + 1):

        hit("space", i, "选中烧肉", 0.5)
        hit("space", i, "加入紫金葫芦", 0.5)
        hit("space", i, "确认放入", 0.5)

        hit("left", i, "左边找酒", 0.5)
        hit("space", i, "加入酒", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待还魂香合成...")
        time.sleep(2.0)

        hit("space", i, "退出界面", 0.5)
        hit("space", i, "再次选酒", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待玉菩提合成")
        time.sleep(2.0)

        hit("esc", i, "ESC退出合成", 0.5)
        hit("right", i, "右边回到烧肉", 0.5)

        show_status(i, "本轮结束，准备下一轮...")
        time.sleep(0.5)

elif choice == "2":

    TOTAL_LOOPS = int(input("请输入需要合成金蚕王的个数: ").strip())
    
    print("\n已选择功能 2，脚本已启动，请在 3 秒内切换回游戏窗口...")
    time.sleep(3)

    for i in range(1, TOTAL_LOOPS + 1):

        hit("space", i, "选中玉菩提", 0.5)
        hit("space", i, "加入", 0.5)
        hit("space", i, "回菜单", 0.5)
        hit("space", i, "再选玉菩提", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待八仙石合成")
        time.sleep(2.0)

        hit("space", i, "选中玉菩提", 0.5)
        hit("space", i, "加入", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待女娲石合成")
        time.sleep(2.0)

        hit("space", i, "选中玉菩提", 0.5)
        hit("space", i, "加入", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待雪蛤蟆合成")
        time.sleep(2.0)

        hit("space", i, "选中玉菩提", 0.5)
        hit("space", i, "加入", 0.5)
        hit("space", i, "开始炼化", 0.5)

        show_status(i, "等待金蚕王合成")
        time.sleep(2.0)

        hit("esc", i, "ESC退出合成", 0.5)

        show_status(i, "本轮结束，准备下一轮...")
        time.sleep(0.5)
else:
    print("\n[错误] 输入无效，请输入数字 1 或 2。")

# 全部结束后换行，防止覆盖最后的提示
print("\n" + "=" * 40)
input("程序运行结束！按回车键关闭窗口...")