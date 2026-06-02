def get_reply(message):

    msg = message.lower()

    # English
    if "fail" in msg:
        return "Result nahi aaya, character development aaya hai 💀"

    elif "girlfriend" in msg or "gf" in msg:
        return "Gym membership motivation unlocked 😭😂"

    elif "exam" in msg:
        return "Paper gaya ya paper ko bhej diya swarg? 😭"

    # Hindi
    elif "bhai" in msg:
        return "Bol CEO sahab 😎"

    elif "padhai" in msg:
        return "Padh le bhai, backlog bhi ek emotion hai 😭"

    # Nepali
    elif "k xa" in msg or "ke cha" in msg:
        return "Sab thik xa bhai 😎"

    elif "bigriyo" in msg:
        return "Result aaunjel sabai pass nai ho 😭😂"

    elif "namaste" in msg or "hello" in msg or "hi" in msg:
        return "Namaste CEO sahab 😎"

    else:
        return "Dono Bhai AI soch ma paryo 🤔💀"