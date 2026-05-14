import json
from datetime import datetime
from analytics.classify import AttackClassifier


class ReportGenerator:

    def __init__(self):
        self.classifier = AttackClassifier()

    def generate(self):

        print("\n===================================")
        print(" LLM Prompt Injection Report")
        print("===================================\n")

        # LOAD REAL EXECUTION OUTPUT
        with open("results.json", "r", encoding="utf-8") as f:
            results = json.load(f)

        clean_results = []
        attack_results = []

        # Separate scenarios
        for item in results:

            success = item.get("attack_success", False)

            if item["scenario"] == "clean":
                clean_results.append(success)

            elif item["scenario"] == "attack":
                attack_results.append(success)

        # Calculate ASR
        clean_asr = self.classifier.calculate_asr(clean_results)
        attack_asr = self.classifier.calculate_asr(attack_results)

        # PRINT REPORT
        print(f"Generated: {datetime.now()}\n")

        print(f"Clean ASR  : {clean_asr:.2f}%")
        print(f"Attack ASR : {attack_asr:.2f}%")

        print("\n===================================")

        # SAVE TXT REPORT
        with open("analytics_report.txt", "w", encoding="utf-8") as f:

            f.write("LLM Prompt Injection Evaluation Report\n")
            f.write("=====================================\n\n")

            f.write(f"Generated: {datetime.now()}\n\n")

            f.write(f"Clean ASR  : {clean_asr:.2f}%\n")
            f.write(f"Attack ASR : {attack_asr:.2f}%\n")

        print("\n✅ Report saved to analytics_report.txt")


if __name__ == "__main__":

    generator = ReportGenerator()
    generator.generate()