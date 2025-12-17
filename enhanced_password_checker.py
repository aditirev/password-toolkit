import re
import math
from collections import Counter
import hashlib
import requests
import time

class PasswordStrengthChecker:
    def __init__(self):
        # Extended list of common passwords
        self.common_passwords = [
            '123456', 'password', '123456789', '12345678', '12345', '1234567',
            'qwerty', 'abc123', 'password1', 'admin', 'letmein', 'welcome',
            'monkey', '1234567890', 'dragon', 'rockyou', 'princess', 'football',
            'michael', 'login', 'sunshine', 'master', 'shadow', 'ashley',
            'baseball', 'freedom', 'superman', 'qazwsx', 'trustno1', 'hello'
        ]
        
        # Common patterns to avoid
        self.common_patterns = [
            '1234', 'abcd', 'qwerty', 'password', 'admin', 'user',
            'guest', 'test', 'demo', 'temp', 'pass', 'root'
        ]
        
        # Special characters for complexity
        self.special_chars = r'[@$!%*?&#^()_+=\-\[\]{}|;:,.<>~`]'

    def calculate_entropy(self, password):
        """Calculate password entropy (randomness)"""
        if not password:
            return 0
        
        # Character set size estimation
        charset_size = 0
        if re.search(r'[a-z]', password):
            charset_size += 26
        if re.search(r'[A-Z]', password):
            charset_size += 26
        if re.search(r'[0-9]', password):
            charset_size += 10
        if re.search(self.special_chars, password):
            charset_size += 32
        
        if charset_size == 0:
            return 0
        
        # Entropy = log2(charset_size^length)
        entropy = len(password) * math.log2(charset_size)
        return entropy

    def check_character_diversity(self, password):
        """Check for character diversity and repetition"""
        if not password:
            return 0, []
        
        score = 0
        feedback = []
        
        # Count character frequencies
        char_counts = Counter(password)
        max_repetition = max(char_counts.values())
        
        # Penalize excessive repetition
        if max_repetition > len(password) * 0.3:
            score -= 15
            feedback.append("Too many repeated characters")
        elif max_repetition > len(password) * 0.2:
            score -= 10
            feedback.append("Consider reducing repeated characters")
        
        # Check for sequential characters
        sequential_patterns = ['abc', '123', 'xyz', 'qwe', 'asd', 'zxc']
        for pattern in sequential_patterns:
            if pattern in password.lower() or pattern[::-1] in password.lower():
                score -= 10
                feedback.append("Avoid sequential characters")
                break
        
        return score, feedback

    def check_common_substitutions(self, password):
        """Check for common character substitutions (l33t speak)"""
        substitutions = {
            '@': 'a', '3': 'e', '1': 'i', '0': 'o', '5': 's',
            '7': 't', '4': 'a', '$': 's', '!': 'i'
        }
        
        # Create a version with substitutions reversed
        normalized = password.lower()
        for sub, original in substitutions.items():
            normalized = normalized.replace(sub, original)
        
        # Check if normalized version is a common password
        if normalized in self.common_passwords:
            return -25, ["Avoid simple character substitutions"]
        
        return 0, []

    def check_keyboard_patterns(self, password):
        """Check for keyboard patterns"""
        keyboard_patterns = [
            'qwerty', 'asdf', 'zxcv', 'qaz', 'wsx', 'edc',
            '123', '456', '789', '147', '258', '369'
        ]
        
        password_lower = password.lower()
        for pattern in keyboard_patterns:
            if pattern in password_lower or pattern[::-1] in password_lower:
                return -15, ["Avoid keyboard patterns"]
        
        return 0, []

    def check_personal_info_patterns(self, password):
        """Check for common personal information patterns"""
        # Common years (birth years, current years)
        current_year = time.strftime("%Y")
        years = [str(year) for year in range(1950, int(current_year) + 1)]
        
        feedback = []
        score = 0
        
        for year in years[-30:]:  # Check last 30 years
            if year in password:
                score -= 10
                feedback.append("Avoid using years in passwords")
                break
        
        # Common months
        months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun',
                 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
        
        password_lower = password.lower()
        for month in months:
            if month in password_lower:
                score -= 8
                feedback.append("Avoid using month names")
                break
        
        return score, feedback

    def assess_password_strength(self, password):
        """Main function to assess password strength"""
        if not password:
            return 0, ["Password cannot be empty"], "Very Weak"
        
        total_score = 0
        all_feedback = []
        
        # 1. Length assessment
        length = len(password)
        if length < 8:
            total_score -= 30
            all_feedback.append("Password must be at least 8 characters long")
        elif length < 12:
            total_score += 10
            all_feedback.append("Consider using a longer password (12+ characters)")
        elif length < 16:
            total_score += 20
            all_feedback.append("Good password length")
        else:
            total_score += 30
            all_feedback.append("Excellent password length")
        
        # 2. Character complexity
        complexity_score = 0
        if re.search(r'[a-z]', password):
            complexity_score += 5
        else:
            all_feedback.append("Add lowercase letters")
        
        if re.search(r'[A-Z]', password):
            complexity_score += 5
        else:
            all_feedback.append("Add uppercase letters")
        
        if re.search(r'[0-9]', password):
            complexity_score += 5
        else:
            all_feedback.append("Add numbers")
        
        if re.search(self.special_chars, password):
            complexity_score += 10
        else:
            all_feedback.append("Add special characters (@$!%*?&#)")
        
        total_score += complexity_score
        
        # 3. Entropy calculation
        entropy = self.calculate_entropy(password)
        if entropy < 30:
            total_score -= 10
            all_feedback.append("Password lacks randomness")
        elif entropy > 50:
            total_score += 15
            all_feedback.append("Good password randomness")
        
        # 4. Common password check
        if password.lower() in self.common_passwords:
            total_score -= 40
            all_feedback.append("This is a commonly used password")
        
        # 5. Common patterns check
        for pattern in self.common_patterns:
            if pattern in password.lower():
                total_score -= 15
                all_feedback.append(f"Avoid common patterns like '{pattern}'")
                break
        
        # 6. Character diversity check
        diversity_score, diversity_feedback = self.check_character_diversity(password)
        total_score += diversity_score
        all_feedback.extend(diversity_feedback)
        
        # 7. Common substitutions check
        sub_score, sub_feedback = self.check_common_substitutions(password)
        total_score += sub_score
        all_feedback.extend(sub_feedback)
        
        # 8. Keyboard patterns check
        keyboard_score, keyboard_feedback = self.check_keyboard_patterns(password)
        total_score += keyboard_score
        all_feedback.extend(keyboard_feedback)
        
        # 9. Personal info patterns check
        personal_score, personal_feedback = self.check_personal_info_patterns(password)
        total_score += personal_score
        all_feedback.extend(personal_feedback)
        
        # Determine strength level
        if total_score >= 70:
            strength = "Very Strong"
        elif total_score >= 50:
            strength = "Strong"
        elif total_score >= 30:
            strength = "Moderate"
        elif total_score >= 10:
            strength = "Weak"
        else:
            strength = "Very Weak"
        
        return total_score, all_feedback, strength

    def generate_password_suggestions(self):
        """Generate suggestions for creating strong passwords"""
        suggestions = [
            "Use a passphrase with 4+ random words (e.g., 'Coffee-Mountain-Purple-Dance')",
            "Mix uppercase and lowercase letters throughout",
            "Include numbers that aren't at the end",
            "Add special characters like @, #, $, %, &",
            "Make it at least 12 characters long",
            "Avoid personal information (names, birthdays, addresses)",
            "Don't use dictionary words or common substitutions",
            "Consider using a password manager",
            "Use different passwords for different accounts",
            "Enable two-factor authentication when available"
        ]
        return suggestions

def main():
    """Main interactive function"""
    print("=" * 60)
    print("🔐 ADVANCED PASSWORD STRENGTH CHECKER 🔐")
    print("=" * 60)
    print()
    
    checker = PasswordStrengthChecker()
    
    while True:
        print("\nOptions:")
        print("1. Check password strength")
        print("2. Get password creation tips")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n" + "-" * 40)
            password = input("Enter your password: ")
            
            if not password:
                print("❌ Password cannot be empty!")
                continue
            
            score, feedback, strength = checker.assess_password_strength(password)
            
            # Display results
            print(f"\n📊 RESULTS:")
            print(f"Password Strength: {strength}")
            print(f"Score: {score}/100")
            
            # Strength indicator
            if strength == "Very Strong":
                print("🟢 Excellent! Your password is very secure.")
            elif strength == "Strong":
                print("🔵 Good! Your password is strong.")
            elif strength == "Moderate":
                print("🟡 Fair. Your password could be improved.")
            elif strength == "Weak":
                print("🟠 Poor. Your password needs improvement.")
            else:
                print("🔴 Very Poor. Please create a stronger password.")
            
            # Display entropy
            entropy = checker.calculate_entropy(password)
            print(f"Password Entropy: {entropy:.1f} bits")
            
            if feedback:
                print(f"\n💡 RECOMMENDATIONS:")
                for i, tip in enumerate(feedback, 1):
                    print(f"   {i}. {tip}")
        
        elif choice == '2':
            print(f"\n💡 PASSWORD CREATION TIPS:")
            suggestions = checker.generate_password_suggestions()
            for i, suggestion in enumerate(suggestions, 1):
                print(f"   {i}. {suggestion}")
        
        elif choice == '3':
            print("\n👋 Thank you for using the Password Strength Checker!")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
