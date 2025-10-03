import math

def test_chet():
    def chet():
        numbers = (3, 7, 36, 8)
        chet_numb = list(filter(lambda x: x % 2 == 0, numbers))
        assert chet_numb == [36, 8]
        print(chet_numb)
    chet()
test_chet()



def test_tit():
    def tit():
        word = ['wosd', 'dog']
        t_word = list(map(lambda x: x.title(), word))
        assert t_word == ['Wosd', 'Dog']
        return t_word
    print(tit())
test_tit()


def test_len_word():
    def len_word():
        words = ["арбуз", "кракозябра", "око", "йена"]
        sorted_by_length = sorted(words, key=len, reverse=True)
        assert sorted_by_length == ['кракозябра', 'арбуз', 'йена', 'око']
        return sorted_by_length
    print(len_word())
test_len_word()


def test_pi():
    def pi_chislo():
        pr_pi = round(math.pi, 2)
        assert pr_pi == 3.14
        return pr_pi
    print(pi_chislo())
test_pi()


def test_sqrt():
    def sqrt(x):
        return math.sqrt(x)
    result = sqrt(9)
    assert result == 3
    print(result)
test_sqrt()


def test_pow():
    def power(x, y):
        return math.pow(x, y)
    result1 = power(2, 3)
    assert result1 == 8
    print(result1)
test_pow()


def test_hypot():
    def hypot(x, y):
        return  math.hypot(x, y)
    result2 = hypot(3, 4)
    assert result2 == 5
    print(result2)
test_hypot()

#без изменений