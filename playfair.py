# ============================================
# ✳️ Playfair Cipher Implementation (Rewritten)
# ============================================

def build_key_square(keyword):
    """ينشئ مربع المفتاح 5x5 من الكلمة السرية"""
    letters = "ABCDEFGHIKLMNOPQRSTUVWXYZ"
    keyword = "".join(ch for ch in keyword.upper() if ch.isalpha()).replace("J", "I")
    result = []
    seen = set()

    # أضف حروف الكلمة المفتاحية بدون تكرار
    for ch in keyword:
        if ch not in seen:
            result.append(ch)
            seen.add(ch)

    # أكمل باقي الحروف
    for ch in letters:
        if ch not in seen:
            result.append(ch)

    # تقسيم القائمة إلى 5 صفوف
    grid = []
    index = 0
    for _ in range(5):
        grid.append(result[index:index + 5])
        index += 5

    return grid


def locate_char(grid, ch):
    """تحديد موقع الحرف داخل المربع"""
    for row_i, row in enumerate(grid):
        if ch in row:
            return row_i, row.index(ch)
    return None, None


def clean_text(msg):
    """تهيئة النص قبل التشفير"""
    msg = msg.upper().replace(" ", "").replace("J", "I")
    pairs = []
    idx = 0
    while idx < len(msg):
        first = msg[idx]
        second = msg[idx + 1] if idx + 1 < len(msg) else 'X'

        if first == second:
            pairs.append(first + 'X')
            idx += 1
        else:
            pairs.append(first + second)
            idx += 2

    # لو آخر زوج ناقص
    if len(pairs[-1]) == 1:
        pairs[-1] += 'X'
    return pairs


def playfair_rule_encrypt(p1, p2, grid):
    """تطبيق قواعد التشفير"""
    r1, c1 = locate_char(grid, p1)
    r2, c2 = locate_char(grid, p2)

    if r1 == r2:  # نفس الصف
        return grid[r1][(c1 + 1) % 5] + grid[r2][(c2 + 1) % 5]
    elif c1 == c2:  # نفس العمود
        return grid[(r1 + 1) % 5][c1] + grid[(r2 + 1) % 5][c2]
    else:  # مستطيل
        return grid[r1][c2] + grid[r2][c1]


def playfair_rule_decrypt(p1, p2, grid):
    """تطبيق قواعد فك التشفير"""
    r1, c1 = locate_char(grid, p1)
    r2, c2 = locate_char(grid, p2)

    if r1 == r2:
        return grid[r1][(c1 - 1) % 5] + grid[r2][(c2 - 1) % 5]
    elif c1 == c2:
        return grid[(r1 - 1) % 5][c1] + grid[(r2 - 1) % 5][c2]
    else:
        return grid[r1][c2] + grid[r2][c1]


def encrypt_message(text, keyword):
    """تشفير رسالة باستخدام Playfair Cipher"""
    grid = build_key_square(keyword)
    digraphs = clean_text(text)
    encrypted = ""

    for pair in digraphs:
        encrypted += playfair_rule_encrypt(pair[0], pair[1], grid)

    return encrypted, grid


def decrypt_message(cipher, keyword):
    """فك تشفير رسالة"""
    grid = build_key_square(keyword)
    pairs = [cipher[i:i+2] for i in range(0, len(cipher), 2)]
    plain = ""

    for pair in pairs:
        plain += playfair_rule_decrypt(pair[0], pair[1], grid)

    return plain


# ===============================
# 🎯 تجربة تشغيل الكود
# ===============================
key_input = "BALLOON"
plain_input = "HELLO WORLD"

cipher_result, key_square = encrypt_message(plain_input, key_input)

print("🔹 Key Square:")
for r in key_square:
    print(" ".join(r))

print("\nOriginal Text :", plain_input)
print("Encrypted Text:", cipher_result)

decrypted_text = decrypt_message(cipher_result, key_input)
print("Decrypted Text:", decrypted_text)
