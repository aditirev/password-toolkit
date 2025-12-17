import random
import string
import secrets

class SecurePasswordGenerator:
    def __init__(self):
        self.lowercase = string.ascii_lowercase
        self.uppercase = string.ascii_uppercase
        self.digits = string.digits
        self.special_chars = '@$!%*?&#^()_+=\-\[\]{}|;:,.<>~`'
        
        # Common words for passphrase generation
        self.words = [
            'apple', 'bridge', 'castle', 'dragon', 'eagle', 'forest', 'guitar',
            'harbor', 'island', 'jungle', 'knight', 'lemon', 'mountain', 'ocean',
            'palace', 'quartz', 'river', 'sunset', 'tiger', 'umbrella', 'valley',
            'wizard', 'yellow', 'zebra', 'coffee', 'purple', 'silver', 'golden',
            'crystal', 'thunder', 'rainbow', 'diamond', 'phoenix', 'galaxy',
            'whisper', 'shadow', 'flame', 'storm', 'breeze', 'meadow'
        ]

    def generate_random_password(self, length=12, include_special=True):
        """Generate a random password with specified criteria"""
        if length < 8:
            length = 8
        
        # Ensure at least one character from each category
        password = [
            secrets.choice(self.lowercase),
            secrets.choice(self.uppercase),
            secrets.choice(self.digits)
        ]
        
        if include_special:
            password.append(secrets.choice(self.special_chars))
        
        # Fill the rest randomly
        all_chars = self.lowercase + self.uppercase + self.digits
        if include_special:
            all_chars += self.special_chars
        
        for _ in range(length - len(password)):
            password.append(secrets.choice(all_chars))
        
        # Shuffle the password
        secrets.SystemRandom().shuffle(password)
        
        return ''.join(password)

    def generate_passphrase(self, num_words=4, separator='-', capitalize=True, add_numbers=True):
        """Generate a passphrase using random words"""
        selected_words = secrets.SystemRandom().sample(self.words, num_words)
        
        if capitalize:
            selected_words = [word.capitalize() for word in selected_words]
        
        passphrase = separator.join(selected_words)
        
        if add_numbers:
            # Add random numbers
            numbers = ''.join([str(secrets.randbelow(10)) for _ in range(2)])
            passphrase += separator + numbers
        
        return passphrase

    def generate_multiple_options(self, count=5):
        """Generate multiple password options"""
        options = []
        
        # Generate different types of passwords
        options.append(("Random Strong (12 chars)", self.generate_random_password(12)))
        options.append(("Random Strong (16 chars)", self.generate_random_password(16)))
        options.append(("Passphrase (4 words)", self.generate_passphrase(4)))
        options.append(("Passphrase (5 words)", self.generate_passphrase(5)))
        options.append(("Complex Random (20 chars)", self.generate_random_password(20)))
        
        return options

def password_generator_menu():
    """Interactive password generator menu"""
    generator = SecurePasswordGenerator()
    
    print("\n" + "=" * 50)
    print("🔑 SECURE PASSWORD GENERATOR 🔑")
    print("=" * 50)
    
    while True:
        print("\nGenerator Options:")
        print("1. Generate random password")
        print("2. Generate passphrase")
        print("3. Generate multiple options")
        print("4. Back to main menu")
        
        choice = input("\nEnter your choice (1-4): ").strip()
        
        if choice == '1':
            try:
                length = int(input("Enter password length (8-50): "))
                if length < 8 or length > 50:
                    print("Length must be between 8 and 50 characters.")
                    continue
                
                include_special = input("Include special characters? (y/n): ").lower().startswith('y')
                password = generator.generate_random_password(length, include_special)
                print(f"\n🔐 Generated Password: {password}")
                
            except ValueError:
                print("Please enter a valid number.")
        
        elif choice == '2':
            try:
                num_words = int(input("Number of words (3-6): "))
                if num_words < 3 or num_words > 6:
                    print("Number of words must be between 3 and 6.")
                    continue
                
                separator = input("Word separator (default: -): ") or '-'
                passphrase = generator.generate_passphrase(num_words, separator)
                print(f"\n🔐 Generated Passphrase: {passphrase}")
                
            except ValueError:
                print("Please enter a valid number.")
        
        elif choice == '3':
            print(f"\n🔐 PASSWORD OPTIONS:")
            options = generator.generate_multiple_options()
            for i, (description, password) in enumerate(options, 1):
                print(f"   {i}. {description}: {password}")
        
        elif choice == '4':
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-4.")

if __name__ == "__main__":
    password_generator_menu()
