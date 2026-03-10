# 문제) 연도가 4로 나눠 떨어지면 윤년.
# 100으로 나눠 떨어지는 건 제외, 400으로 나눠 떨어지는 연도는 윤년.

year = int(input("년도 입력"))

if year % 4 == 0 and year % 1000 != 0:
    print("윤년")
else:
    print("평년")