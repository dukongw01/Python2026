# 문제) 학점계산기
# 국어, 영어, 수학 3개
# 평균학점 : 90이상 A 80이상 B, 70이상 C, 60이상 D 이하는 F
# 각 과목은 40점 미만일시 '과목 낙제'
# '과목 낙제'가 없다는 조건하에 평균 학점 출력
# f-string 이용

kok = int(input("국어:"))
eng = int(input("영어:"))
soo = int(input("수학:"))

score = (kok+eng+soo)  # 총점 => 100 + 50 + 60 => 210
avg = score / 3
# 평균 => 총점 / 과목의 개수

if kok < 40 or eng < 40 or soo < 40 :
    print("과락")
else:
    if avg >= 90:
        print("A")
    elif avg >= 80:
        print("B")
    elif avg >= 70:
        print("C")
    elif avg >= 60:
        print("D")
    else:
        print("F")
    print(f"평균:{avg:.2f}")