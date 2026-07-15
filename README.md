# 🌌 VoidLauncher

<p align="center">
  <img src="https://img.shields.io/badge/python-3.8%2B-blue.svg?style=for-the-badge&logo=python&logoColor=white" alt="Python Version">
  <img src="https://img.shields.io/badge/library-minecraft--launcher--lib-green.svg?style=for-the-badge" alt="Minecraft Launcher Lib">
  <img src="https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg?style=for-the-badge" alt="Platform Support">
  <img src="https://img.shields.io/badge/latest-v0.5--open__beta-purple.svg?style=for-the-badge" alt="Latest Release">
</p>

---

<p align="center">
  <b>Выбор языка / Language Selection:</b><br>
  👉 <a href="#-русский-перевод"><b>Русский (Russian)</b></a> | 👉 <a href="#-english-version"><b>English</b></a>
</p>

---

## 🇷🇺 Русский перевод

**VoidLauncher** — это легковесный, производительный и кроссплатформенный консольный (CLI) лаунчер для Minecraft, написанный на языке программирования Python. Проект ориентирован на максимальное быстродействие, автономность и отсутствие лишнего графического интерфейса. Вы можете полностью управлять установкой, переключением версий, аккаунтами и RAM напрямую из вашего терминала.

---

### 📂 Структура репозитория

В репозитории находятся папки с различными этапами разработки лаунчера:

1.  **[VoidLauncher_0.5-open_beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_0.5-open_beta)** `(Текущая / Самая последняя версия)`
    *   Полностью обновленная архитектура.
    *   Цветной терминальный интерфейс с адаптивными рамками.
    *   Автономная папка `.voidlauncher` в системных директориях для сохранения чистоты проекта.
    *   Поддержка 22 версий (от 1.7.10 до 1.21.5).
    *   Разделение версий по категориям (Vanilla, OptiFine, Forge).
2.  **[VoidLauncher_v3-beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_v3-beta)** — Экспериментальный Vanilla-ориентированный лаунчер (21 версия, от 1.7.10 до 1.21.4).
3.  **[VoidLauncher_0.4-beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_0.4-beta)** `(Legacy)` — Старая стабильная бета-версия.

---

### 🌌 Ключевые возможности v0.5 (Open Beta)

*   🎨 **Интерактивный цветной UI** — Информативные консольные блоки, цветные индикаторы выполнения (ProgressBar) при скачивании версий, визуальные маркеры установленных версий (`✓` / `✗`).
*   👥 **Менеджер профилей и аккаунтов** — Хранение неограниченного числа оффлайн-аккаунтов. Добавление, удаление, просмотр даты создания и переключение текущего профиля прямо в терминале.
*   📦 **Поддержка релизов и модификаций** — Возможность выбрать не только чистую версию (Vanilla), но и подготовить профили под моды (Forge) и оптимизацию (OptiFine).
*   💾 **Оптимизированное хранение данных** — Игровые файлы и конфигурация лаунчера перенесены в домашнюю директорию пользователя (`%APPDATA%/.voidlauncher` для Windows, `~/.voidlauncher` для Linux/macOS). Это защищает файлы игры от случайного удаления при очистке папки лаунчера.
*   ☕ **Авто-поиск среды выполнения Java** — Лаунчер автоматически ищет Java в системе по стандартным путям, избавляя вас от необходимости прописывать путь вручную.
*   ⚙️ **Гибкая конфигурация RAM** — Удобная настройка аргументов JVM (`-Xms` и `-Xmx`) для плавной работы игры.

---

### 📥 Быстрый старт и Установка

#### 1. Системные требования
*   **Python:** 3.8 или выше.
*   **Java:**
    *   Для Minecraft 1.7.10 - 1.12.2: Java 8 (JRE 1.8)
    *   Для Minecraft 1.16.5 - 1.17.1: Java 16 или выше
    *   Для Minecraft 1.18+: Java 17 или выше
    *   Для Minecraft 1.20.5+: Java 21 или выше

#### 2. Установка библиотек
Перейдите в директорию версии 0.5:
```bash
cd VoidLauncher_0.5-open_beta
```
Установите зависимости:
```bash
pip install -r requirements.txt
# или вручную:
pip install minecraft-launcher-lib requests tqdm
```

#### 3. Запуск лаунчера
```bash
python Voidlauncher_0.5.py
```

---

### 🎮 Руководство по использованию

1.  **Выбор языка:** При первом запуске скрипт предложит вам выбрать язык.
2.  **Создание аккаунта:** Перейдите в меню `Управление аккаунтами (3)` -> `Добавить (1)`. Введите желаемый ник. Чтобы переключиться на него, используйте пункт `Переключить аккаунт (3)`.
3.  **Выбор категории:** В главном меню выберите категорию `Настройки (5)` -> `Выбор категории (или прямо через меню выбора версий)`. По умолчанию стоит Vanilla.
4.  **Скачивание игры:** Перейдите в `Скачать версию (2)`. С помощью кнопок `n` (вперед) и `p` (назад) перемещайтесь по страницам. Введите номер версии на текущей странице, чтобы начать установку.
5.  **Запуск:** Убедитесь, что нужная версия выбрана в пункте `Выбрать версию (1)`. После этого в главном меню выберите `Запустить Minecraft (4)`.

---

### ⚙️ Файлы конфигурации

Все настройки лаунчера находятся в формате JSON:

`config.json`
```json
{
  "language": "ru",
  "version": "2",
  "category": "vanilla",
  "ram_min": 2,
  "ram_max": 4
}
```

`accounts.json`
```json
{
  "accounts": [
    {
      "nickname": "Player",
      "created": "2026-07-15 20:12:00"
    }
  ],
  "current": "Player"
}
```

---

### 🔧 Решение проблем

*   **Проблема с запуском Minecraft 1.20+ (не запускается после скачивания):** Убедитесь, что у вас установлена Java 17/21. Старые версии Java 8 не поддерживают новые версии Minecraft.
*   **Зависание на загрузке библиотек:** Перезапустите лаунчер, удалив папку зависшей версии из `.voidlauncher/minecraft/versions/`.

---

## 🇺🇸 English Version

**VoidLauncher** is a lightweight, high-performance, cross-platform console (CLI) launcher for Minecraft, written in Python. The project focuses on speed, autonomy, and the absence of a bulky graphical user interface. You can completely manage your game installation, version switching, account profiles, and RAM allocation directly from your terminal.

---

### 📂 Repository Structure

The repository contains directories representing different stages of the launcher's development:

1.  **[VoidLauncher_0.5-open_beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_0.5-open_beta)** `(Current / Active Version)`
    *   Fully rewritten architecture.
    *   Colored terminal UI with adaptive box styling.
    *   Autonomous `.voidlauncher` system folder to keep the project directory clean.
    *   Supports 22 versions (from 1.7.10 to 1.21.5).
    *   Game categorization (Vanilla, OptiFine, Forge).
2.  **[VoidLauncher_v3-beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_v3-beta)** — Experimental vanilla-focused launcher (21 versions, from 1.7.10 to 1.21.4).
3.  **[VoidLauncher_0.4-beta](file:///C:/Users/Vitek/Desktop/VoidLauncher/VoidLauncher_0.4-beta)** `(Legacy)` — Older stable beta version.

---

### 🌌 Key Features of v0.5 (Open Beta)

*   🎨 **Interactive Colored UI** — Beautiful terminal menus, styled download ProgressBars, and visual markers for installed versions (`✓` / `✗`).
*   👥 **Profile & Account Manager** — Store unlimited offline account profiles. Add, remove, view creation dates, and switch profiles directly from the console menu.
*   📦 **Releases & Modding Support** — Choose between Vanilla, OptiFine (optimization, in development), and Forge (modding, in development) categories.
*   💾 **Smart Data Storage** — All game files, configurations, and logs are stored inside the user's home directory (`%APPDATA%/.voidlauncher` on Windows, `~/.voidlauncher` on Linux/macOS) to keep the script folder clean.
*   ☕ **Automatic Java Detection** — Automatically searches the system for Java executables along default environment paths.
*   ⚙️ **RAM & JVM Customization** — Modify the JVM allocation options (`-Xms` and `-Xmx`) directly inside the settings menu.

---

### 📥 Installation & Quick Start

#### 1. System Requirements
*   **Python:** 3.8 or higher.
*   **Java:**
    *   For Minecraft 1.7.10 - 1.12.2: Java 8 (JRE 1.8)
    *   For Minecraft 1.16.5 - 1.17.1: Java 16 or higher
    *   For Minecraft 1.18+: Java 17 or higher
    *   For Minecraft 1.20.5+: Java 21 or higher

#### 2. Dependency Installation
Navigate to the version 0.5 folder:
```bash
cd VoidLauncher_0.5-open_beta
```
Install the required libraries:
```bash
pip install -r requirements.txt
# or manually:
pip install minecraft-launcher-lib requests tqdm
```

#### 3. Run the Launcher
```bash
python Voidlauncher_0.5.py
```

---

### 🎮 User Walkthrough

1.  **Language Selection:** During the first startup, you will be prompted to select your preferred language.
2.  **Create an Account:** Go to `Account Management (3)` -> `Add (1)`. Input your username. To switch active profiles, select `Switch Account (3)`.
3.  **Select Category:** Navigate to `Settings (5)` -> `Select Category`. Choose between Vanilla, OptiFine, or Forge.
4.  **Download Version:** Select `Download Version (2)` in the main menu. Use `n` (next) and `p` (prev) keys to turn pages. Enter the version number shown on the current page to start installation.
5.  **Launch:** Make sure your downloaded version is active by choosing it in `Select Version (1)`. Go back to the main menu and select `Launch Minecraft (4)`.

---

### ⚙️ Configuration Files

All data is structured in clean JSON files:

`config.json`
```json
{
  "language": "en",
  "version": "2",
  "category": "vanilla",
  "ram_min": 2,
  "ram_max": 4
}
```

`accounts.json`
```json
{
  "accounts": [
    {
      "nickname": "Player",
      "created": "2026-07-15 20:12:00"
    }
  ],
  "current": "Player"
}
```

---

### 🔧 Troubleshooting

*   **Minecraft 1.20+ crashes or won't start after download:** Make sure Java 17/21 is installed. Older Java 8 environments do not support modern versions.
*   **Download gets stuck:** Restart the launcher. Delete the corrupted version directory inside `.voidlauncher/minecraft/versions/` and retry with a stable internet connection.

---

## 📱 Социальные сети & Social Links (Vitek91130)

*   🧑‍💻 **GitHub:** [@Vitek91130DDLC](https://github.com/Vitek91130DDLC)
*   ✈️ **Telegram:** [VoidLauncher Channel](https://t.me/voidlauncher)
*   💬 **EMail:** [Support EMail](voidlauncher1225@gmail.com)
*   🎥 **YouTube:** [@Vitek91130](https://www.youtube.com/@Vitek91130)
*   🎵 **TikTok:** [@voidlauncher7](https://tiktok.com/@voidlauncher7)

---

> [!NOTE]
> VoidLauncher is actively developed. Automatic mod installers for Forge and OptiFine setups are currently in progress and will release in future builds.
