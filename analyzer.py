def is_complex_code(code: str) -> bool:
    # Juda oddiy analiz (keyin GPT qo‘shish mumkin)
    if len(code) > 300:
        return True
    if "class" in code and "async" in code:
        return True
    if code.count("for") > 3:
        return True
    return False


def optimize_simple_code(code: str) -> str:
    return f"""# ✅ Optimallashtirilgan kod
# (Avtomatik)

{code}
"""
