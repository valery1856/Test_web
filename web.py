import requests

# Сгенерированные фейковые учетные данные для сайтов
WEB_CREDENTIALS = {
    },
    "gitverse": {
        "url": "https://gitverse.com/api",
        "username": "gitverse_web",
        "password": "GitVerse_Web_!pw99"
    },
    "sberlinux": {
        "url": "https://sberlinux.com/api",
        "username": "linux_web",
        "password": "SberLinuxWeb_123"
    },
    "platform_v": {
        "url": "https://platform-v.ru/api",
        "username": "platform_web",
        "password": "Platf0rmV_Web_pw77"
    }
}


def connect_site(service_name: str):
    """Авторизация на сайте"""
    creds = WEB_CREDENTIALS.get(service_name)
    if not creds:
        raise ValueError(f"Сервис '{service_name}' не найден")

    try:
        session = requests.Session()
        # Допустим, авторизация через POST (пример)
        resp = session.post(
            f"{creds['url']}/login",
            json={"username": creds["username"], "password": creds["password"]},
            timeout=10
        )
        resp.raise_for_status()
        print(f"✅ Успешное подключение к сайту {service_name}")
        return session, creds["url"]
    except Exception as e:
        print(f"❌ Ошибка подключения к сайту {service_name}: {e}")
        return None, None


def search_user(service_name: str, email: str):
    """Поиск пользователя по email через REST API"""
    session, base_url = connect_site(service_name)
    if not session:
        return

    try:
        # Пример запроса поиска
        resp = session.get(f"{base_url}/users", params={"email": email}, timeout=10)
        resp.raise_for_status()
        data = resp.json()

        if data:
            print(f"🔎 Найдены результаты для {email}:")
            print(data)
        else:
            print(f"❌ Пользователь {email} не найден на сайте {service_name}")
    except Exception as e:
        print(f"❌ Ошибка поиска на сайте {service_name}: {e}")


# Пример использования
if __name__ == "__main__":
    search_user("platform_v", "ivanov.i@platformv.ru")
