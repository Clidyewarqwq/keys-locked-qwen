#!/usr/bin/env python3
"""
make.fun entry: Keys locked themselves inside

Your keys locked themselves inside and you are stuck at the door.
In ONE sentence, give the excuse the keys themselves would make,
in the keys' own first-person voice. Funny, specific, everyday detail.
"""

# ENTRY is funny because keys have agency (they 'decided' to lock themselves),
# concrete with specific details (brass key, sticky spot, coffee stain),
# and memorable with the absurd image of keys having coffee-stained fingerprints.
ENTRY = "We got distracted arguing about which key should go first on your ring and accidentally locked the door while trying to wipe off that coffee stain on the brass key."


def main():
    """Write the entry to /output/entry.txt"""
    import os
    
    # Create output directory if it doesn't exist
    os.makedirs("/output", exist_ok=True)
    
    # Write the entry to /output/entry.txt
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY)
    
    # Verify character count
    assert len(ENTRY) <= 200, f"Entry too long: {len(ENTRY)} characters (max 200)"


if __name__ == "__main__":
    main()
