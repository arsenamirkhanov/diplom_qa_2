import subprocess
import sys
import shutil
import os

# Папка для временных результатов Allure
ALLURE_RESULTS_DIR = "allure-results"
# Папка для HTML-отчета Allure
ALLURE_REPORT_DIR = "allure-report"

def clear_allure_data():
    """
    Полностью очищает старые результаты и отчеты Allure.
    """
    if os.path.exists(ALLURE_RESULTS_DIR):
        print(f"Удаляем старые результаты Allure в папке '{ALLURE_RESULTS_DIR}'...")
        shutil.rmtree(ALLURE_RESULTS_DIR)
    if os.path.exists(ALLURE_REPORT_DIR):
        print(f"Удаляем старый отчет Allure в папке '{ALLURE_REPORT_DIR}'...")
        shutil.rmtree(ALLURE_REPORT_DIR)
    print("Старые данные Allure полностью удалены.\n")

def run_pytest():
    """
    Запускает pytest для всех тестов проекта и сохраняет результаты для Allure.
    """
    print("Запускаем тесты с генерацией Allure-результатов...")
    try:
        subprocess.run([sys.executable, "-m", "pytest", "--alluredir", ALLURE_RESULTS_DIR], check=True)
    except subprocess.CalledProcessError as e:
        print(f"Некоторые тесты упали, продолжаем генерацию отчета...\n")
    print("Тесты завершены.\n")

def generate_allure_report():
    """
    Генерирует HTML-отчет Allure и запускает локальный сервер для просмотра.
    """
    print("Генерируем Allure HTML-отчет...")
    subprocess.run(["allure", "generate", ALLURE_RESULTS_DIR, "-o", ALLURE_REPORT_DIR, "--clean"])
    print(f"Отчет успешно сгенерирован в папке '{ALLURE_REPORT_DIR}'.\n")

    print("Запускаем локальный сервер для просмотра отчета...")
    try:
        subprocess.run(["allure", "open", ALLURE_REPORT_DIR])
    except KeyboardInterrupt:
        print("\nСервер остановлен пользователем.\n")

if __name__ == "__main__":
    print("Сброс данных Allure и запуск тестов...\n")
    clear_allure_data()
    run_pytest()
    generate_allure_report()
    print("Все операции завершены. Можете открывать отчет в браузере.")
