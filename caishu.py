import random
number = random.randint(1,100)
guess = int(input("猜一个1到100之间的数字："))
while True:
    if guess == number:
        print("恭喜你，猜对了！")
        break
    elif guess < number:
        print("太小了，请再试一次。")
    else:
        print("太大了，请再试一次。")
    guess = int(input("猜一个1到100之间的数字："))时