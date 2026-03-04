class Solution:
    def isPalindrome(self, s: str) -> bool:
        # Ініціалізація двох вказівників
        left = 0
        right = len(s) - 1

        # Рух назустріч один одному
        while left < right:
            # Пропускаємо не букви і не цифри зліва
            while left < right and not s[left].isalnum():
                left += 1

            # Пропускаємо також справа
            while left < right and not s[right].isalnum():
                right -= 1

            # Зводимо до нижнього регістру та порівнюємо
            if s[left].lower() != s[right].lower():
                return False

            # Якщо однакові - продовжуємо звужувати вікно
            left += 1
            right -= 1

        return True


# Тестування алгоритму
sol = Solution()

print("Приклад 1 ('A man, a plan, a canal: Panama'):", sol.isPalindrome("A man, a plan, a canal: Panama"))
print("Приклад 2 ('race a car'):", sol.isPalindrome("race a car"))
print("Приклад 3 (' '):", sol.isPalindrome(" "))
print("Self-Check ('.,'):", sol.isPalindrome(".,"))