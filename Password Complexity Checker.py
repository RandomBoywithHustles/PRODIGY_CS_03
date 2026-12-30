import re


def assess_password(password: str) -> dict:
    checks = {
        "length_8": len(password) >= 8,
        "length_12": len(password) >= 12,
        "uppercase": bool(re.search(r"[A-Z]", password)),
        "lowercase": bool(re.search(r"[a-z]", password)),
        "digit": bool(re.search(r"\d", password)),
        "special": bool(re.search(r"[^A-Za-z0-9]", password)),
    }

    score = sum(checks.values())  # 0 to 6

    if score <= 2:
        rating = "Weak"
    elif score <= 4:
        rating = "Moderate"
    elif score == 5:
        rating = "Strong"
    else:
        rating = "Very Strong"

    suggestions = []
    if not checks["length_8"]:
        suggestions.append("Use at least 8 characters.")
    elif not checks["length_12"]:
        suggestions.append("Aim for 12+ characters for stronger protection.")
    if not checks["uppercase"]:
        suggestions.append("Add at least one uppercase letter (A-Z).")
    if not checks["lowercase"]:
        suggestions.append("Add at least one lowercase letter (a-z).")
    if not checks["digit"]:
        suggestions.append("Add at least one number (0-9).")
    if not checks["special"]:
        suggestions.append("Add at least one special character (e.g., !, @, #, $).")

    return {
        "score": score,
        "max_score": 6,
        "rating": rating,
        "checks": checks,
        "suggestions": suggestions,
    }


def main() -> None:
    password = input("Enter a password to evaluate: ")
    result = assess_password(password)

    print(f"\nStrength: {result['rating']} ({result['score']}/{result['max_score']})")
    print("Criteria:")
    labels = {
        "length_8": "At least 8 characters",
        "length_12": "12+ characters (bonus)",
        "uppercase": "Uppercase letter",
        "lowercase": "Lowercase letter",
        "digit": "Number",
        "special": "Special character",
    }
    for key, label in labels.items():
        status = "PASS" if result["checks"][key] else "FAIL"
        print(f"  [{status}] {label}")

    if result["suggestions"]:
        print("\nHow to improve:")
        for tip in result["suggestions"]:
            print(f"  - {tip}")
    else:
        print("\nNice—your password meets all checks in this scorer.")


if __name__ == "__main__":
    main()
