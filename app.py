# Print a greeting for a valid non-empty name.
def greet(name):
    # Validate that the caller passed a string.
    if not isinstance(name, str):
        raise TypeError("name must be a string")

    cleaned_name = name.strip()

    # Reject blank names after removing extra whitespace.
    if not cleaned_name:
        raise ValueError("name cannot be empty")

    print(f"Hello, {cleaned_name}! Welcome to the world of programming.")


# Example usage with a valid name.
greet("Alan")