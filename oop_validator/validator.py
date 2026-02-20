class DataValidator:
    """A class to validate incoming system data based on specific rules."""
    
    def __init__(self, validation_strictness="High"):
        self.strictness = validation_strictness
        self.error_logs = []

    def validate_email(self, email):
        """Checks if an email has basic formatting."""
        if "@" in email and "." in email:
            return True
        self.error_logs.append(f"Invalid email format: {email}")
        return False

    def validate_price(self, price):
        """Checks if a product price is a positive number."""
        if isinstance(price, (int, float)) and price > 0:
            return True
        self.error_logs.append(f"Invalid price value: {price}")
        return False

    def print_report(self):
        """Displays the validation results."""
        print(f"--- Validation Report (Strictness: {self.strictness}) ---")
        if not self.error_logs:
            print("Status: SUCCESS. All data is valid.")
        else:
            print(f"Status: FAILED. Found {len(self.error_logs)} errors:")
            for error in self.error_logs:
                print(f" -> {error}")

if __name__ == "__main__":
    # Simulating data validation (setting up the foundation for Week 4's e-commerce API)
    system_validator = DataValidator()
    
    # Test cases
    system_validator.validate_email("akash@innomatics.com")
    system_validator.validate_email("invalid-email-format")
    system_validator.validate_price(1499.00)
    system_validator.validate_price(-50)
    
    system_validator.print_report()