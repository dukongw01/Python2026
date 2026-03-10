# input ("안내 문구") : 키보드로 값 입력 받는다.
# 단, input()으로 입력받은 모든 값은 문자이다.
# 계산이 필요한 정수나 실수는 반드시 형변환을 해야한다.
# int (input("국어점수:"))
var = int(input("정수 입력1:"))
var2 = int(input("정수 입력2:"))
total = var+var2
print(total)

#2. input()으로 2개의 값을 받고 더하기, 빼기, 곱하기, 나누기 연산을 하여 그 결과를 출력하는 코드를 작성하시오
var3 = int(input("첫 번째 숫자:"))
var4 = int(input("두 번째 숫자:"))
pls = var3+var4
mis = var3-var4
mlt = var3*var4
div = var3/var4
print(pls)
print(mis)
print(mlt)
print(div)

#3. 사용자로부터 이름, 키, 체중 값을 입력 받아 비만도를 구하고  출력하는 코드를 작성하시오.
name = input("이름")
hight = 
weight = (hight-100) * 0.9
weight2 = (hight-100) * 0.9
obesi = (weight / weight2) * 100
print("-"*40)
#f-string : 소수 둘째자리까지 출력 .2f
print(f"{name}님의 비만도는 {obesi:.2f}%입니다.")
print("-"*40)