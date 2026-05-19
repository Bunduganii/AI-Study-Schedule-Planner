import os

# ANSI Colors for terminal styling
C, G, Y, R, E = '\033[96m', '\033[92m', '\033[93m', '\033[91m', '\033[0m'
db = {}

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

def ai_priority(diff, days):
    """AI Logic: Assigns weight based on difficulty and time left."""
    weights = {'easy': 1.0, 'medium': 2.0, 'hard': 3.0}
    w = weights.get(diff.lower(), 2.0)
    # Decision tree: The fewer the days and the harder the subject, the higher the priority
    return w / max(1, days) 

def add_subject():
    print(f"\n{C}=== ADD SUBJECT ==={E}")
    name = input("Subject Name: ").strip()
    diff = input("Difficulty (Easy/Medium/Hard): ").strip()
    try:
        days = int(input("Days to Exam: "))
        db[name] = {'diff': diff, 'days': days, 'done': False}
        print(f"{G}✅ {name} added!{E}")
    except ValueError:
        print(f"{R}❌ Invalid days!{E}")

def mark_done():
    print(f"\n{C}=== MARK COMPLETE ==={E}")
    name = input("Subject Name: ").strip()
    if name in db:
        db[name]['done'] = True
        print(f"{G}🎉 {name} done! AI will re-optimize the schedule.{E}")
    else:
        print(f"{R}❌ Not found.{E}")

def generate_schedule():
    active = {k: v for k, v in db.items() if not v['done']}
    if not active:
        return print(f"\n{G}🎉 All caught up! No active subjects.{E}")
        
    try:
        hours = float(input(f"\n{Y}Available study hours today: {E}"))
    except ValueError:
        return print(f"{R}❌ Invalid hours!{E}")

    # AI Decision-making: Rank and distribute time based on priority score
    ranked = {k: ai_priority(v['diff'], v['days']) for k, v in active.items()}
    total_weight = sum(ranked.values())
    
    clear()
    print(f"\n{C}=== 🧠 AI OPTIMIZED STUDY PLAN ==={E}")
    
    # Sort subjects by priority score (descending)
    for name, score in sorted(ranked.items(), key=lambda x: x[1], reverse=True):
        alloc = (score / total_weight) * hours
        data = active[name]
        urgency = f"{R}⚠️ URGENT{E}" if data['days'] <= 3 else f"{G}📅 On Track{E}"
        
        print(f"{Y}📚 {name.upper()}{E} [{data['diff'].capitalize()}]")
        print(f"   ⏳ Study Time: {C}{alloc:.1f} hours{E} | Status: {urgency}")
        print("-" * 35)

def main():
    clear()
    while True:
        print(f"\n{Y}🤖 AI PLANNER MENU{E}")
        print("1. Add Subject")
        print("2. Generate AI Schedule")
        print("3. Mark Completed")
        print("4. Exit")
        choice = input(f"{C}Select option: {E}")
        
        if choice == '1': add_subject()
        elif choice == '2': generate_schedule()
        elif choice == '3': mark_done()
        elif choice == '4': break
        else: print(f"{R}Invalid choice.{E}")

if __name__ == "__main__":
    main()
