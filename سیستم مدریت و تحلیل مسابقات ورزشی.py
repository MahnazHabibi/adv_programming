import os
import numpy as np
class Athlete:
    def __init__(self, athlete_id, name, performance):
        self.athlete_id = athlete_id
        self.name = name
        self.performance = performance
    def calculate_points(self):
        return self.performance
class Runner(Athlete):
    def calculate_points(self):
        return max(0, 1000 - self.performance * 10)
class Swimmer(Athlete):
    def calculate_points(self):
        return max(0, 1000 - self.performance * 20)
class Weightlifter(Athlete):
    def calculate_points(self):
        return self.performance * 2
class Competition:
    def __init__(self, name):
        self.name = name
        self.results = {}
    def add_result(self, athlete):
        if athlete.athlete_id in self.results:
            print("این شناسه قبلا ثبت شده است.")
            return
        points = athlete.calculate_points()
        self.results[athlete.athlete_id] = {
            "name": athlete.name,
            "sport": type(athlete).__name__,
            "performance": athlete.performance,
            "points": points
        }
        print("اطلاعات با موفقیت ثبت شد.")
    def search_athlete(self, athlete_id):
        if athlete_id in self.results:
            print(self.results[athlete_id])
        else:
            print("ورزشکار پیدا نشد.")
    def show_results(self):
        if not self.results:
            print("هنوز نتیجه ای ثبت نشده است.")
            return
        for athlete_id, info in self.results.items():
            print(athlete_id, info)
    def analyze_results(self):
        if not self.results:
            print("نتیجه ای برای تحلیل وجود ندارد.")
            return
        scores = np.array([
            info["points"] for info in self.results.values()
        ])
        print("میانگین امتیازات:", np.mean(scores))
        print("بهترین امتیاز:", np.max(scores))
        best_id = max(
            self.results,
            key=lambda x: self.results[x]["points"]
        )
        print("ورزشکار برتر:", self.results[best_id]["name"])
    def save_results(self):
        os.makedirs("results", exist_ok=True)
        with open("results/results.txt", "w", encoding="utf-8") as file:
            for athlete_id, info in self.results.items():
                file.write(
        print( f"{athlete_id} - {info}\n")
                )
        print("نتایج در پوشه results ذخیره شدند.")
competition = Competition("مسابقات ورزشی")
while True:
    print("\n--- سیستم مدیریت مسابقات ---")
    print("1. ثبت ورزشکار")
    print("2. جستجوی ورزشکار")
    print("3. نمایش نتایج")
    print("4. تحلیل امتیازات")
    print("5. ذخیره نتایج")
    print("6. خروج")
    choice = input("انتخاب کنید: ")
    try:
        if choice == "1":
            athlete_id = input("شناسه ورزشکار: ")
            name = input("نام ورزشکار: ")
            print("1. دوومیدانی")
            print("2. شنا")
            print("3. وزنه برداری")
            sport = input("رشته ورزشی: ")
            performance = float(input("مقدار عملکرد ورزشی: "))
            if sport == "1":
                athlete = Runner(athlete_id, name, performance)
            elif sport == "2":
                athlete = Swimmer(athlete_id, name, performance)
            elif sport == "3":
                athlete = Weightlifter(athlete_id, name, performance)
            else:
                print("رشته ورزشی نامعتبر است.")
                continue
            competition.add_result(athlete)
        elif choice == "2":
            athlete_id = input("شناسه ورزشکار: ")
            competition.search_athlete(athlete_id)
        elif choice == "3":
            competition.show_results()
        elif choice == "4":
            competition.analyze_results()
        elif choice == "5":
            competition.save_results()
        elif choice == "6":
            print("برنامه پایان یافت.")
            break
        else:
            print("گزینه نامعتبر است.")
    except ValueError:
        print("لطفا مقدار عددی معتبر وارد کنید.")