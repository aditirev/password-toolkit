#!/usr/bin/env python3
"""
Complete Password Security Toolkit
Run this script to access all password tools
"""

from enhanced_password_checker import PasswordStrengthChecker, main as checker_main
from password_generator import password_generator_menu

def main_menu():
    """Main menu for the password toolkit"""
    print("=" * 60)
    print("🛡️  COMPLETE PASSWORD SECURITY TOOLKIT  🛡️")
    print("=" * 60)
    print("Your one-stop solution for password security!")
    print()
    
    while True:
        print("🔧 MAIN MENU:")
        print("1. 🔍 Password Strength Checker")
        print("2. 🔑 Secure Password Generator") 
        print("3. 📚 Security Best Practices")
        print("4. 🚪 Exit")
        
        choice = input("\nSelect an option (1-4): ").strip()
        
        if choice == '1':
            checker_main()
        
        elif choice == '2':
            password_generator_menu()
        
        elif choice == '3':
            show_security_tips()
        
        elif choice == '4':
            print("\n🛡️ Stay secure! Goodbye! 🛡️")
            break
        
        else:
            print("❌ Invalid choice. Please enter 1-4.")

def show_security_tips():
    """Display comprehensive security best practices"""
    print("\n" + "=" * 60)
    print("📚 PASSWORD SECURITY BEST PRACTICES")
    print("=" * 60)
    
    tips = [
        ("🔐 Password Creation", [
            "Use unique passwords for every account",
            "Make passwords at least 12 characters long",
            "Include uppercase, lowercase, numbers, and symbols",
            "Avoid personal information (names, birthdays, etc.)",
            "Consider using passphrases with random words"
        ]),
        
        ("🛡️ Password Management", [
            "Use a reputable password manager",
            "Enable two-factor authentication (2FA) everywhere",
            "Regularly update passwords for important accounts",
            "Never share passwords via email or text",
            "Use different passwords for work and personal accounts"
        ]),
        
        ("⚠️ Security Warnings", [
            "Never reuse passwords across multiple sites",
            "Don't store passwords in browsers on shared computers",
            "Be cautious of phishing emails asking for passwords",
            "Change passwords immediately if a breach is suspected",
            "Avoid using public Wi-Fi for sensitive logins"
        ]),
        
        ("🔄 Regular Maintenance", [
            "Review and update passwords quarterly",
            "Remove unused accounts and services",
            "Monitor accounts for suspicious activity",
            "Keep security software updated",
            "Backup important account recovery information"
        ])
    ]
    
    for category, tip_list in tips:
        print(f"\n{category}:")
        for tip in tip_list:
            print(f"   • {tip}")
    
    print(f"\n💡 Remember: The strongest password is useless if it's reused everywhere!")
    input("\nPress Enter to continue...")

if __name__ == "__main__":
    main_menu()
