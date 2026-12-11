def swap_keys_and_values(mapping):
    if len(set(mapping.values())) != len(mapping):
        raise ValueError("Dictionary values must be unique to swap keys and values.")
    return {value: key for key, value in mapping.items()}


capitals = {"Pakistan": "Islamabad", "France": "Paris", "Japan": "Tokyo"}
print("Original:", capitals)
print("Swapped:", swap_keys_and_values(capitals))
