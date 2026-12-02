
# ==============================
# خوارزمية تشفير النصوص بالضرب
# ==============================


# تعريف أكواد الرموز

SPACE = 100

ONE = 101
TWO = 102
THREE = 103
FOUR = 104
FIVE = 105
SIX = 106
SEVEN = 107
EIGHT = 108
NINE = 109

A = 110
B = 111
C = 112
D = 113
E = 114
F = 115
G = 116
H = 117
I = 118
J = 119
K = 120
L = 121
M = 122
N = 123
O = 124
P = 125
Q = 126
R = 127
S = 128
T = 129
U = 130
V = 131
W = 132
X = 133
Y = 134
Z = 135

ZERO = 136


# انشاء قاموس يربط كل رمز بكوده الرقمي

codes = {
    " ": SPACE,

    "1": ONE,
    "2": TWO,
    "3": THREE,
    "4": FOUR,
    "5": FIVE,
    "6": SIX,
    "7": SEVEN,
    "8": EIGHT,
    "9": NINE,
    "0": ZERO,

    "A": A,
    "B": B,
    "C": C,
    "D": D,
    "E": E,
    "F": F,
    "G": G,
    "H": H,
    "I": I,
    "J": J,
    "K": K,
    "L": L,
    "M": M,
    "N": N,
    "O": O,
    "P": P,
    "Q": Q,
    "R": R,
    "S": S,
    "T": T,
    "U": U,
    "V": V,
    "W": W,
    "X": X,
    "Y": Y,
    "Z": Z
}


# تحويل النص الى عدد

def convert_to_number(text, allow_spaces):

    # تحويل جميع الحروف الى أحرف كبيرة
    text = text.upper()
    result = ""

    # قراءة كل رمز وتحويله الى كوده الرقمي
    for character in text:

        # منع المسافات في المفتاح
        if character == " " and allow_spaces == False:
            raise ValueError("Spaces are not allowed in the key.")

        # التحقق من ان الرمز موجود في القاموس
        if character not in codes:
            raise ValueError("Invalid character: " + character)

        # اضافة الكود الرقمي الى النتيجة
        result = result + str(codes[character])

    return int(result)


# تحويل العدد الى نص

def convert_to_text(number):

    # تحويل العدد إلى نص لتسهيل تقسيمه
    number = str(number)

    # التحقق من أن عدد الأرقام يقبل التقسيم إلى مجموعات من ثلاثة
    if len(number) % 3 != 0:
        raise ValueError("Invalid encrypted data.")

    result = ""

    # قراءة العدد على شكل مجموعات، كل مجموعة تتكون من ثلاثة أرقام
    for i in range(0, len(number), 3):

        # استخراج مجموعة مكونة من ثلاثة أرقام
        code = int(number[i:i + 3])

        found = False

        # البحث عن الرمز الذي يطابق الكود الرقمي
        for character in codes:

            if codes[character] == code:
                result = result + character
                found = True
                break

        # إظهار خطأ اذا لم يتم العثور على الكود
        if found == False:
            raise ValueError("Invalid character code.")

    return result


# عملية التشفير

def encrypt():

    print("\n--- Encryption ---")

    # ادخال مفتاح التشفير والنص الأصلي
    key = input("Enter key: ")
    text = input("Enter text: ")

    # تحويل المفتاح والنص الى أعداد
    key_number = convert_to_number(key, False)
    text_number = convert_to_number(text, True)

    # ضرب عدد النص في عدد المفتاح
    encrypted = key_number * text_number

    # عرض النص المشفر
    print("\nEncrypted Text:")
    print(encrypted)


# عملية فك التشفير

def decrypt():

    print("\n--- Decryption ---")

    # ادخال مفتاح التشفير والنص المشفر
    key = input("Enter key: ")
    encrypted = input("Enter encrypted numbers: ")

    # تحويل المفتاح الى عدد
    key_number = convert_to_number(key, False)

    # التحقق من أن النص المشفر ليس فارغا
    if encrypted == "":
        raise ValueError("Encrypted data cannot be empty.")

    # التحقق من أن النص المشفر يحتوي على أرقام فقط
    for character in encrypted:

        if character not in "0123456789":
            raise ValueError("Encrypted data must contain numbers only.")

    encrypted_number = int(encrypted)

    # التحقق من صحة العدد المشفر
    if encrypted_number <= 0:
        raise ValueError("Invalid encrypted data.")

    # التأكد من أن عملية القسمة لا تحتوي على باقٍ
    if encrypted_number % key_number != 0:
        raise ValueError("Incorrect key or encrypted data.")

    # قسمة النص المشفر على المفتاح لاستعادة العدد الأصلي
    text_number = encrypted_number // key_number

    # تحويل العدد المستعاد إلى نص
    decrypted = convert_to_text(text_number)

    # عرض النص بعد فك التشفير
    print("\nDecrypted Text:")
    print(decrypted)


def main():

    # عرض القائمة الرئيسية
    print("==============================")
    print("     MULTIPLICATION CIPHER")
    print("==============================")

    print("\n1. Encrypt")
    print("2. Decrypt")

    # اختيار العملية المطلوبة
    choice = input("\nChoose operation: ")

    try:

        # تنفيذ عملية التشفير
        if choice == "1":
            encrypt()

        # تنفيذ عملية فك التشفير
        elif choice == "2":
            decrypt()

        # التعامل مع الاختيارات غير الصحيحة
        else:
            print("\nInvalid choice.")

    # عرض الاخطاء عند حدوثها
    except ValueError as error:
        print("\nError:", error)


# تشغيل البرنامج

main()
