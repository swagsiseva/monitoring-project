import time
import urllib.request
import subprocess
import os
import configparser


# Загружаем конфигурацию из файла config.ini
config = configparser.ConfigParser()
config.read("config.ini")

# Читаем параметры из секций. Если чего-то нет, используем значения по умолчанию.
APP_URL = config.get("app", "url", fallback="http://localhost:8080")
CHECK_INTERVAL = config.getint("app", "check_interval", fallback=5)
LOG_FILE = config.get("logs", "path", fallback="logs/monitor.log")
RESTART_COMMAND = config.get("server", "command",
                             fallback="python3 myproject/serv.py")


def log(message: str) -> None:
    timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
    line = f"[{timestamp}] {message}"

    # Убеждаемся, что директория для логов существует
    os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

    # Записываем строку в файл логов
    with open(LOG_FILE, "a") as f:
        f.write(line + "\n")

    # Печатаем сообщение в консоль
    print(line)


def is_app_alive() -> bool:
    try:
        urllib.request.urlopen(APP_URL, timeout=2)
        return True
    except Exception:
        return False


def restart_app() -> None:
    """
    Перезапускает приложение, используя команду из конфигурации.
    """
    log("Приложение не отвечает. Выполняется перезапуск.")

    # Разбиваем строку команды по пробелам, чтобы передать списком
    cmd_parts = RESTART_COMMAND.split()

    subprocess.Popen(cmd_parts)


if __name__ == "__main__":
    log("Мониторинг запущен.")

    while True:
        if is_app_alive():
            log("Приложение работает.")
        else:
            restart_app()

        time.sleep(CHECK_INTERVAL)
