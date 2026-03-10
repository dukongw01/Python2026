# 다중 if문
# if 조건식 :
#       print("출력")
#elif 조건식 :
#       print("출력")
#else:
#       print("출력")


#정수 입력시 0이면 0, 0보다 크면 양수 아니면 음수 출력

num = int(input("수 입력:"))
if num == 0:
    print("0이다")
elif num > 0:
    print("양수다")
else:
    print("음수다")