from datetime import datetime, timedelta

def create_study_plan():
    print("📚 Smart Study Planner")
    print("-" * 30)

    subjects = []
    num_subjects = int(input("How many subjects do you have? "))

    # Collect subjects
    for i in range(num_subjects):
        name = input(f"Enter subject {i+1} name: ")
        priority = int(input(f"Priority for {name} (1 = High, 3 = Low): "))
        subjects.append((name, priority))

    # Sort by priority
    subjects.sort(key=lambda x: x[1])

    total_hours = float(input("How many hours can you study today? "))
    hours_per_subject = total_hours / len(subjects)

    print("\n🗓️ Your Smart Study Plan:")
    print("-" * 30)

    start_time = datetime.strptime("17:00", "%H:%M")  # starts at 5 PM

    for subject, _ in subjects:
        end_time = start_time + timedelta(hours=hours_per_subject)

        print(
            f"📖 {subject}: "
            f"{start_time.strftime('%I:%M %p')} - "
            f"{end_time.strftime('%I:%M %p')}"
        )

        start_time = end_time

    print("\n✅ Stay consistent and focused!")

if __name__ == "__main__":
    create_study_plan(