import json

hour = int(input("Enter hour (1-24): "))
minute = int(input("Enter minute (1-60): "))

try:
    with open("custom_verses.json", "r") as f:
        data = json.load(f)
except FileNotFoundError:
    data = []

found = False

for entry in data:
    if entry["hour"] == hour:
        for verse in entry["verses"]:
            if verse["minute"] == minute:
                print(f"Verse for {hour:02}:{minute:02}")
                print(f"{verse['reference']} — {verse['text']}")
                found = True
                break
    if found:
        break

if not found:
    print("No verse assigned for this time.")
    new_verse = input("Would you like to add a verse for this time? (y/n): ").strip().lower()

    if new_verse == 'y':
        verse_text = input("Enter the verse text: ").strip()
        reference = input("Enter the verse reference (e.g., John 3:16): ").strip()

        verse_entry = {
            "minute": minute,
            "text": verse_text,
            "reference": reference
        }

        for entry in data:
            if entry["hour"] == hour:
                entry["verses"].append(verse_entry)
                break
        else:
            data.append({
                "hour": hour,
                "verses": [verse_entry]
            })

        with open("custom_verses.json", "w") as file:
            json.dump(data, file, indent=4)

        print("Verse added successfully!")
    else:
        print("No verse added.")

