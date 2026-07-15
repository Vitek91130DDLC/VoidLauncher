#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VoidLauncher v0.5 beta by Vitek91130
Полностью переписанный с нуля - Open Beta
"""

import os
import sys
import json
import subprocess
import platform
import shutil
import re
from pathlib import Path
from datetime import datetime

# Попытка импорта библиотек
try:
    import minecraft_launcher_lib as mll
    USE_MLL = True
except ImportError:
    USE_MLL = False

# Цвета для терминала
class Color:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    
    BLACK = '\033[30m'
    RED = '\033[31m'
    GREEN = '\033[32m'
    YELLOW = '\033[33m'
    BLUE = '\033[34m'
    MAGENTA = '\033[35m'
    CYAN = '\033[36m'
    WHITE = '\033[37m'
    
    BRIGHT_BLACK = '\033[90m'
    BRIGHT_RED = '\033[91m'
    BRIGHT_GREEN = '\033[92m'
    BRIGHT_YELLOW = '\033[93m'
    BRIGHT_BLUE = '\033[94m'
    BRIGHT_MAGENTA = '\033[95m'
    BRIGHT_CYAN = '\033[96m'
    BRIGHT_WHITE = '\033[97m'

TRANSLATIONS = {
    "ru": {
        "welcome": "  🌌 VoidLauncher v0.5 beta 🌌",
        "open_beta": "ОТКРЫТАЯ БЕТА - Тестируем новые фичи!",
        "press_enter": "\nНажмите Enter...",
        "social_links_title": "\n📱 Социальные сети:",
        "where_links": "Куда вставлять ссылки:",
        "main_menu_title": "ГЛАВНОЕ МЕНЮ",
        "select_category": "Выбрать категорию",
        "select_version": "Выбрать версию",
        "download_version": "Скачать версию",
        "manage_accounts": "Управление аккаунтами",
        "launch_minecraft": "Запустить Minecraft",
        "settings": "Настройки",
        "exit": "Выход",
        "current_account": "Аккаунт: ",
        "current_category": "Категория: ",
        "current_version": "Версия: ",
        "current_ram": "RAM: ",
        "gb": "ГБ",
        "your_choice": "Ваш выбор",
        "goodbye": "👋 До свидания! / Goodbye!",
        "exiting": "👋 Выход... / Exiting...",
        "critical_error": "Критическая ошибка",
        "category_title": "ВЫБОР КАТЕГОРИИ",
        "vanilla_desc": "Vanilla (чистый MC)",
        "optifine_desc": "OptiFine (оптимизация)",
        "forge_desc": "Forge (моды)",
        "back": "Назад",
        "versions_title": "Версии",
        "download_title": "Скачать",
        "page": "Стр",
        "prev_page": "p - Пред. стр.",
        "next_page": "n - След. стр.",
        "version_selected": "Выбрана",
        "already_installed": "Уже установлена",
        "download_failed": "Ошибка загрузки!",
        "download_complete": "Загрузка завершена!",
        "status": "Статус",
        "downloading": "Загрузка",
        "download_header": "    VoidLauncher - Загрузка",
        "launch_header": "       VoidLauncher - Запуск",
        "not_installed": "Версия не установлена!",
        "download_prompt": "Скачать версию? (y/n)",
        "autoinstall": "Автоустановка",
        "in_development": "Эта функция в разработке",
        "vanilla_downloaded": "Скачана ванильная версия",
        "java_not_found": "Java не найдена!",
        "install_java": "Установите Java: https://www.java.com/",
        "mll_required_launch": "Требуется minecraft-launcher-lib для запуска",
        "mll_required_download": "Требуется minecraft-launcher-lib для загрузки",
        "mc_console": "     VoidLauncher - Консоль MC",
        "mc_started": "Minecraft запущен!",
        "mc_closed": "     VoidLauncher - MC Закрыт",
        "launch_error": "Ошибка запуска",
        "accounts_title": "АККАУНТЫ",
        "add": "Добавить",
        "remove": "Удалить",
        "switch": "Переключить",
        "list": "Список",
        "add_account_header": "╔═══ ДОБАВИТЬ АККАУНТ ═══╗",
        "nickname": "Никнейм",
        "added": "Добавлен",
        "cannot_delete_last": "Нельзя удалить последний аккаунт!",
        "remove_account_header": "╔═══ УДАЛИТЬ АККАУНТ ═══╗",
        "number": "Номер",
        "removed": "Удалён",
        "invalid_choice": "Неверный выбор!",
        "switch_account_header": "╔═══ ПЕРЕКЛЮЧИТЬ АККАУНТ ═══╗",
        "switched": "Переключено",
        "no_accounts": "Нет аккаунтов!",
        "accounts_list_header": "      СПИСОК АККАУНТОВ",
        "change_ram": "Настроить RAM",
        "info": "Информация",
        "social": "Социальные сети",
        "change_lang": "Сменить язык",
        "current_ram_info": "Текущий RAM",
        "min_ram": "Минимум RAM (ГБ)",
        "max_ram": "Максимум RAM (ГБ)",
        "ram_changed": "RAM изменён",
        "invalid_number": "Неверное число!",
        "info_header": "   VoidLauncher - Информация",
        "path": "Папка",
        "game": "Игра",
        "java": "Java",
        "found": "✓ Найдена",
        "not_found": "✗ Не найдена",
        "installed": "✓ Установлена",
        "not_installed_status": "✗ Не установлена",
        "mll_not_installed_warn": "minecraft-launcher-lib не установлена",
        "mll_not_installed_info": "Некоторые функции будут недоступны",
        "mll_not_installed_install": "Установите: pip install minecraft-launcher-lib",
        "tiktok_info": "TikTok - для видео о лаунчере",
        "tg_info": "Telegram - новости и обновления",
        "yt_info": "YouTube - туториалы и гайды",
        "github_info": "GitHub - исходный код",
        "discord_info": "Discord - поддержка и общение",
        "wexlor_info": "Wexlor - отличный сервер с хорошим комьюнити",
        "change_lang_header": " СМЕНИТЬ ЯЗЫК / CHANGE LANGUAGE ",
        "lang_changed": "Язык изменен на Русский!"
    },
    "en": {
        "welcome": "  🌌 VoidLauncher v0.5 beta 🌌",
        "open_beta": "OPEN BETA - Testing new features!",
        "press_enter": "\nPress Enter...",
        "social_links_title": "\n📱 Social Links:",
        "where_links": "Where to put links:",
        "main_menu_title": "MAIN MENU",
        "select_category": "Select Category",
        "select_version": "Select Version",
        "download_version": "Download Version",
        "manage_accounts": "Account Management",
        "launch_minecraft": "Launch Minecraft",
        "settings": "Settings",
        "exit": "Exit",
        "current_account": "Account: ",
        "current_category": "Category: ",
        "current_version": "Version: ",
        "current_ram": "RAM: ",
        "gb": "GB",
        "your_choice": "Your choice",
        "goodbye": "👋 Goodbye!",
        "exiting": "👋 Exiting...",
        "critical_error": "Critical error",
        "category_title": "SELECT CATEGORY",
        "vanilla_desc": "Vanilla (clean MC)",
        "optifine_desc": "OptiFine (optimization)",
        "forge_desc": "Forge (mods)",
        "back": "Back",
        "versions_title": "Versions",
        "download_title": "Download",
        "page": "Page",
        "prev_page": "p - Prev. page",
        "next_page": "n - Next page",
        "version_selected": "Selected",
        "already_installed": "Already installed",
        "download_failed": "Download failed!",
        "download_complete": "Download complete!",
        "status": "Status",
        "downloading": "Downloading",
        "download_header": "    VoidLauncher - Downloading",
        "launch_header": "       VoidLauncher - Launching",
        "not_installed": "Version not installed!",
        "download_prompt": "Download version? (y/n)",
        "autoinstall": "Auto-installing",
        "in_development": "This feature is in development",
        "vanilla_downloaded": "Vanilla version downloaded",
        "java_not_found": "Java not found!",
        "install_java": "Please install Java: https://www.java.com/",
        "mll_required_launch": "minecraft-launcher-lib is required to launch",
        "mll_required_download": "minecraft-launcher-lib is required to download",
        "mc_console": "     VoidLauncher - MC Console",
        "mc_started": "Minecraft started!",
        "mc_closed": "     VoidLauncher - MC Closed",
        "launch_error": "Launch error",
        "accounts_title": "ACCOUNTS",
        "add": "Add",
        "remove": "Remove",
        "switch": "Switch",
        "list": "List",
        "add_account_header": "╔═══ ADD ACCOUNT ═══╗",
        "nickname": "Nickname",
        "added": "Added",
        "cannot_delete_last": "Cannot delete the last account!",
        "remove_account_header": "╔═══ REMOVE ACCOUNT ═══╗",
        "number": "Number",
        "removed": "Removed",
        "invalid_choice": "Invalid choice!",
        "switch_account_header": "╔═══ SWITCH ACCOUNT ═══╗",
        "switched": "Switched",
        "no_accounts": "No accounts!",
        "accounts_list_header": "        ACCOUNT LIST",
        "change_ram": "Configure RAM",
        "info": "Information",
        "social": "Social Networks",
        "change_lang": "Change Language",
        "current_ram_info": "Current RAM",
        "min_ram": "Minimum RAM (GB)",
        "max_ram": "Maximum RAM (GB)",
        "ram_changed": "RAM changed",
        "invalid_number": "Invalid number!",
        "info_header": "   VoidLauncher - Information",
        "path": "Folder",
        "game": "Game",
        "java": "Java",
        "found": "✓ Found",
        "not_found": "✗ Not found",
        "installed": "✓ Installed",
        "not_installed_status": "✗ Not installed",
        "mll_not_installed_warn": "minecraft-launcher-lib is not installed",
        "mll_not_installed_info": "Some features will be unavailable",
        "mll_not_installed_install": "Install: pip install minecraft-launcher-lib",
        "tiktok_info": "TikTok - for launcher videos",
        "tg_info": "Telegram - news and updates",
        "yt_info": "YouTube - tutorials and guides",
        "github_info": "GitHub - source code",
        "discord_info": "Discord - support and chat",
        "wexlor_info": "Wexlor - great server with good community",
        "change_lang_header": " СМЕНИТЬ ЯЗЫК / CHANGE LANGUAGE ",
        "lang_changed": "Language changed to English!"
    }
}


class SocialLinks:
    """Социальные сети"""
    TIKTOK = "https://tiktok.com/@voidlauncher7"
    TELEGRAM = "https://t.me/voidlauncher"
    YOUTUBE = "https://www.youtube.com/@Vitek91130"
    GITHUB = "https://github.com/Vitek91130DDLC"
    DISCORD = "https://discord.gg/GbBGgtGVpa"
    WEXLOR = "https://t.me/Wexlorourbot"

class Config:
    """Конфигурация лаунчера"""
    
    def __init__(self, config_file):
        self.config_file = config_file
        self.data = {
            'language': 'ru',
            'version': '2',
            'category': 'vanilla',
            'ram_min': 2,
            'ram_max': 4
        }
        self.load()
    
    def load(self):
        """Загрузка конфигурации"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded = json.load(f)
                    self.data.update(loaded)
        except Exception as e:
            print(c(f"Ошибка загрузки конфига: {e}", Color.RED))
    
    def save(self):
        """Сохранение конфигурации"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(c(f"Ошибка сохранения конфига: {e}", Color.RED))
    
    def get(self, key, default=None):
        """Получить значение"""
        return self.data.get(key, default)
    
    def set(self, key, value):
        """Установить значение"""
        self.data[key] = value
        self.save()


class AccountManager:
    """Менеджер аккаунтов"""
    
    def __init__(self, accounts_file):
        self.accounts_file = accounts_file
        self.accounts = []
        self.current = None
        self.load()
    
    def load(self):
        """Загрузка аккаунтов"""
        try:
            if os.path.exists(self.accounts_file):
                with open(self.accounts_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.accounts = data.get('accounts', [])
                    current_nick = data.get('current')
                    
                    # Найти текущий аккаунт
                    for acc in self.accounts:
                        if acc['nickname'] == current_nick:
                            self.current = acc
                            break
                    
                    # Если не нашли - взять первый
                    if not self.current and self.accounts:
                        self.current = self.accounts[0]
        except Exception as e:
            print(c(f"Ошибка загрузки аккаунтов: {e}", Color.RED))
    
    def save(self):
        """Сохранение аккаунтов"""
        try:
            data = {
                'accounts': self.accounts,
                'current': self.current['nickname'] if self.current else None
            }
            with open(self.accounts_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(c(f"Ошибка сохранения аккаунтов: {e}", Color.RED))
    
    def add(self, nickname):
        """Добавить аккаунт"""
        if any(acc['nickname'] == nickname for acc in self.accounts):
            return False, "Аккаунт уже существует"
        
        account = {
            'nickname': nickname,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.accounts.append(account)
        self.current = account
        self.save()
        return True, "Аккаунт добавлен"
    
    def remove(self, nickname):
        """Удалить аккаунт"""
        for i, acc in enumerate(self.accounts):
            if acc['nickname'] == nickname:
                self.accounts.pop(i)
                
                if self.current and self.current['nickname'] == nickname:
                    self.current = self.accounts[0] if self.accounts else None
                
                self.save()
                return True, "Аккаунт удалён"
        
        return False, "Аккаунт не найден"
    
    def switch(self, nickname):
        """Переключить аккаунт"""
        for acc in self.accounts:
            if acc['nickname'] == nickname:
                self.current = acc
                self.save()
                return True, "Переключено"
        
        return False, "Аккаунт не найден"
    
    def get_current_nickname(self):
        """Получить текущий никнейм"""
        return self.current['nickname'] if self.current else "Player"


class VersionManager:
    """Менеджер версий"""
    
    def __init__(self):
        # 22 версии для каждой категории
        self.versions = {
            "1": "1.7.10",
            "2": "1.8.9",
            "3": "1.9.4",
            "4": "1.10.2",
            "5": "1.11.2",
            "6": "1.12.2",
            "7": "1.13.2",
            "8": "1.14.4",
            "9": "1.15.2",
            "10": "1.16.5",
            "11": "1.17.1",
            "12": "1.18.2",
            "13": "1.19.2",
            "14": "1.19.4",
            "15": "1.20.1",
            "16": "1.20.2",
            "17": "1.20.4",
            "18": "1.20.6",
            "19": "1.21",
            "20": "1.21.1",
            "21": "1.21.4",
            "22": "1.21.5"
        }
    
    def get_display_name(self, key, category):
        """Получить отображаемое имя версии"""
        version = self.versions.get(key, "Unknown")
        
        if category == "vanilla":
            return f"Minecraft {version}"
        elif category == "optifine":
            return f"OptiFine {version}"
        elif category == "forge":
            return f"Forge {version}"
        
        return version
    
    def get_version_id(self, key, category):
        """Получить ID версии для установки"""
        version = self.versions.get(key, "1.8.9")
        
        if category == "vanilla":
            return version
        elif category == "optifine":
            return f"{version}-optifine"
        elif category == "forge":
            return f"{version}-forge"
        
        return version
    
    def get_base_version(self, version_id):
        """Получить базовую версию из ID"""
        return version_id.split('-')[0]


class UI:
    """Интерфейс лаунчера"""
    
    @staticmethod
    def t(key):
        """Получить перевод для UI"""
        lang = getattr(UI, 'lang', 'ru')
        return TRANSLATIONS.get(lang, TRANSLATIONS['ru']).get(key, key)
    
    @staticmethod
    def clear():
        """Очистка экрана"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def header():
        """Шапка"""
        width = 46
        print(c("╔" + "═" * width + "╗", Color.CYAN))
        
        line1 = "  🌌 VoidLauncher v0.5 beta 🌌"
        padding1 = width - visible_len(line1)
        print(c("║", Color.CYAN) + c(line1, Color.BRIGHT_MAGENTA) + " " * padding1 + c("║", Color.CYAN))
        
        line2 = "       by Vitek91130"
        padding2 = width - visible_len(line2)
        print(c("║", Color.CYAN) + c(line2, Color.BRIGHT_YELLOW) + " " * padding2 + c("║", Color.CYAN))
        
        print(c("╚" + "═" * width + "╝", Color.CYAN))
        print(c("⚠️  " + UI.t("open_beta"), Color.BRIGHT_YELLOW))
    
    @staticmethod
    def box_start(title):
        """Начало блока"""
        width = 36
        print(c("\n╔" + "═" * width + "╗", Color.CYAN))
        padding = width - visible_len(f" {title}")
        print(c("║", Color.CYAN) + c(f" {title}", Color.BRIGHT_WHITE) + " " * padding + c("║", Color.CYAN))
        print(c("╠" + "═" * width + "╣", Color.CYAN))
    
    @staticmethod
    def box_item(num, text, icon=""):
        """Элемент блока"""
        width = 36
        item_str = f" {num}. "
        if icon:
            item_str += f"{icon}"
        item_str += f"{text}"
        
        padding = width - visible_len(item_str)
        if padding < 0:
            padding = 0
        print(c("║", Color.CYAN) + item_str + " " * padding + c("║", Color.CYAN))
    
    @staticmethod
    def box_end():
        """Конец блока"""
        width = 36
        print(c("╚" + "═" * width + "╝", Color.CYAN))
    
    @staticmethod
    def input_prompt(text):
        """Запрос ввода"""
        return input(c(f"\n► {text}: ", Color.BRIGHT_CYAN))
    
    @staticmethod
    def info(text):
        """Информационное сообщение"""
        print(c(f"ℹ️   {text}", Color.BRIGHT_BLUE))
    
    @staticmethod
    def success(text):
        """Успешное сообщение"""
        print(c(f"✓ {text}", Color.GREEN))
    
    @staticmethod
    def error(text):
        """Ошибка"""
        print(c(f"✗ {text}", Color.RED))
    
    @staticmethod
    def warning(text):
        """Предупреждение"""
        print(c(f"⚠️  {text}", Color.YELLOW))
    
    @staticmethod
    def press_enter():
        """Ожидание Enter"""
        input(c(UI.t("press_enter"), Color.BRIGHT_BLACK))
    
    @staticmethod
    def social_links():
        """Социальные сети"""
        print(c(UI.t("social_links_title"), Color.BRIGHT_CYAN))
        print(f"  {c('TikTok:', Color.MAGENTA)} {SocialLinks.TIKTOK}")
        print(f"  {c('Telegram:', Color.BLUE)} {SocialLinks.TELEGRAM}")
        print(f"  {c('YouTube:', Color.RED)} {SocialLinks.YOUTUBE}")
        print(f"  {c('GitHub:', Color.WHITE)} {SocialLinks.GITHUB}")
        print(f"  {c('Discord:', Color.BRIGHT_BLUE)} {SocialLinks.DISCORD}")
        print(f"  {c('Wexlor: ', Color.BLUE)} {SocialLinks.WEXLOR}")

class VoidLauncher:
    """Главный класс лаунчера"""
    
    def __init__(self):
        # Определяем директорию
        if platform.system() == "Windows":
            appdata = os.getenv('APPDATA')
            self.base_dir = os.path.join(appdata, '.voidlauncher')
        else:
            home = os.path.expanduser("~")
            self.base_dir = os.path.join(home, '.voidlauncher')
        
        # Создаём директории
        os.makedirs(self.base_dir, exist_ok=True)
        self.minecraft_dir = os.path.join(self.base_dir, "minecraft")
        os.makedirs(self.minecraft_dir, exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "versions"), exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "libraries"), exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "assets"), exist_ok=True)
        
        # Инициализация модулей
        self.config = Config(os.path.join(self.base_dir, "config.json"))
        self.accounts = AccountManager(os.path.join(self.base_dir, "accounts.json"))
        self.versions = VersionManager()
        
        # Устанавливаем язык в UI
        UI.lang = self.config.get('language', 'ru')
        
        # Создаём аккаунт по умолчанию если нужно
        if not self.accounts.accounts:
            self.accounts.add("Player")
        
        # Категории
        self.categories = {
            "vanilla": "Vanilla",
            "optifine": "OptiFine",
            "forge": "Forge"
        }
    
    def t(self, key):
        """Получить перевод для текущего языка"""
        lang = self.config.get('language', 'ru')
        return TRANSLATIONS.get(lang, TRANSLATIONS['ru']).get(key, key)
    
    def check_version_installed(self, version_id):
        """Проверка установки версии"""
        base_version = self.versions.get_base_version(version_id)
        version_path = os.path.join(self.minecraft_dir, "versions", base_version)
        version_jar = os.path.join(version_path, f"{base_version}.jar")
        version_json = os.path.join(version_path, f"{base_version}.json")
        return os.path.exists(version_jar) and os.path.exists(version_json)
    
    def find_java(self):
        """Поиск Java"""
        if USE_MLL:
            try:
                return mll.utils.get_java_executable()
            except:
                pass
        
        java_paths = ['java']
        
        if platform.system() == "Windows":
            java_paths.extend([
                r'C:\Program Files\Java\jre1.8.0_351\bin\java.exe',
                r'C:\Program Files (x86)\Common Files\Oracle\Java\javapath\java.exe'
            ])
        else:
            java_paths.extend([
                '/usr/bin/java',
                '/usr/lib/jvm/default-java/bin/java'
            ])
        
        for java_path in java_paths:
            try:
                result = subprocess.run(
                    [java_path, '-version'],
                    capture_output=True,
                    timeout=5
                )
                if result.returncode == 0:
                    return java_path
            except:
                continue
        
        return None
    
    def download_version(self, version, version_name):
        """Загрузка версии"""
        if not USE_MLL:
            UI.error(self.t("mll_required_download"))
            UI.info(self.t("mll_not_installed_install"))
            UI.press_enter()
            return False
        
        UI.clear()
        UI.header()
        
        width = 40
        print(c("\n╔" + "═" * width + "╗", Color.CYAN))
        line = self.t("download_header")
        padding = width - visible_len(line)
        print(c("║", Color.CYAN) + c(line, Color.BRIGHT_MAGENTA) + " " * padding + c("║", Color.CYAN))
        print(c("╚" + "═" * width + "╝", Color.CYAN))
        
        print(c(f"\n⏳ {self.t('downloading')}: ", Color.YELLOW) + c(version_name, Color.BRIGHT_WHITE))
        print("─" * 50)
        
        try:
            current_progress = 0
            
            def set_status(status):
                print(c(f"{self.t('status')}: {status}", Color.CYAN))
            
            def set_progress(progress):
                nonlocal current_progress
                if current_progress != progress:
                    current_progress = progress
                    bar_length = 40
                    filled = int(bar_length * progress / 100)
                    bar = c('█' * filled, Color.GREEN) + c('░' * (bar_length - filled), Color.BRIGHT_BLACK)
                    percent = c(f'{progress}%', Color.BRIGHT_CYAN)
                    print(f"\r[{bar}] {percent}", end='', flush=True)
            
            def set_max(new_max):
                pass
            
            callback = {
                "setStatus": set_status,
                "setProgress": set_progress,
                "setMax": set_max
            }
            
            mll.install.install_minecraft_version(
                version,
                self.minecraft_dir,
                callback=callback
            )
            
            print(c(f"\n\n✓ {self.t('download_complete')}", Color.GREEN))
            return True
            
        except Exception as e:
            print(c(f"\n\n✗ {self.t('download_failed')}", Color.RED))
            print(c(f"{self.t('error')}: {str(e)}", Color.RED))
            return False
    
    def launch_minecraft(self):
        """Запуск Minecraft"""
        UI.clear()
        UI.header()
        
        # Получаем текущую версию
        key = self.config.get('version', '2')
        category = self.config.get('category', 'vanilla')
        
        version_name = self.versions.get_display_name(key, category)
        version_id = self.versions.get_version_id(key, category)
        base_version = self.versions.get_base_version(version_id)
        
        nickname = self.accounts.get_current_nickname()
        ram_min = self.config.get('ram_min', 2)
        ram_max = self.config.get('ram_max', 4)
        
        width = 40
        print(c("\n╔" + "═" * width + "╗", Color.CYAN))
        line = self.t("launch_header")
        padding = width - visible_len(line)
        print(c("║", Color.CYAN) + c(line, Color.BRIGHT_MAGENTA) + " " * padding + c("║", Color.CYAN))
        print(c("╚" + "═" * width + "╝", Color.CYAN))
        
        print(c(f"\n{self.t('current_version')} ", Color.CYAN) + c(version_name, Color.BRIGHT_WHITE))
        print(c(f"{self.t('current_account')} ", Color.CYAN) + c(nickname, Color.BRIGHT_WHITE))
        print(c(f"{self.t('current_ram')} ", Color.CYAN) + c(f"{ram_min}-{ram_max} {self.t('gb')}", Color.BRIGHT_WHITE))
        
        # Проверка установки
        if not self.check_version_installed(version_id):
            UI.error(self.t("not_installed"))
            
            if USE_MLL:
                choice = UI.input_prompt(self.t("download_prompt"))
                if choice.lower() in ['y', 'yes', 'д', 'да']:
                    if self.download_version(base_version, version_name):
                        
                        # Для OptiFine/Forge показываем сообщение
                        if category in ['optifine', 'forge']:
                            print(c(f"\n⏳ {self.t('autoinstall')} {category}...", Color.YELLOW))
                            UI.info(self.t("in_development"))
                            UI.info(self.t("vanilla_downloaded"))
                        
                        UI.press_enter()
                else:
                    return
            else:
                UI.press_enter()
                return
        
        # Проверка Java
        java_path = self.find_java()
        if not java_path:
            UI.error(self.t("java_not_found"))
            UI.info(self.t("install_java"))
            UI.press_enter()
            return
        
        # Запуск
        if not USE_MLL:
            UI.error(self.t("mll_required_launch"))
            UI.press_enter()
            return
        
        try:
            options = {
                'username': nickname,
                'uuid': '',
                'token': '',
                'jvmArguments': [f'-Xmx{ram_max}G', f'-Xms{ram_min}G'],
                'launcherName': "VoidLauncher",
                'launcherVersion': "0.5-beta"
            }
            
            minecraft_command = mll.command.get_minecraft_command(
                base_version,
                self.minecraft_dir,
                options
            )
            
            width = 40
            print(c("\n╔" + "═" * width + "╗", Color.CYAN))
            line = self.t("mc_console")
            padding = width - visible_len(line)
            print(c("║", Color.CYAN) + c(line, Color.BRIGHT_MAGENTA) + " " * padding + c("║", Color.CYAN))
            print(c("╚" + "═" * width + "╝", Color.CYAN))
            UI.success(self.t("mc_started"))
            print("─" * 60)
            
            process = subprocess.Popen(
                minecraft_command,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                text=True,
                bufsize=1
            )
            
            for line in process.stdout:
                print(line, end='')
            
            process.wait()
            
            print("─" * 60)
            print(c("\n╔" + "═" * width + "╗", Color.CYAN))
            line = self.t("mc_closed")
            padding = width - visible_len(line)
            print(c("║", Color.CYAN) + c(line, Color.BRIGHT_MAGENTA) + " " * padding + c("║", Color.CYAN))
            print(c("╚" + "═" * width + "╝", Color.CYAN))
            
        except Exception as e:
            UI.error(f"{self.t('launch_error')}: {str(e)}")
        
        UI.press_enter()
    
    def select_category(self):
        """Выбор категории"""
        UI.clear()
        UI.header()
        
        UI.box_start(self.t("category_title"))
        UI.box_item("1", self.t("vanilla_desc"), c("", Color.GREEN))
        UI.box_item("2", self.t("optifine_desc"), c("", Color.YELLOW))
        UI.box_item("3", self.t("forge_desc"), c("", Color.RED))
        UI.box_item("0", self.t("back"))
        UI.box_end()
        
        choice = UI.input_prompt(self.t("your_choice"))
        
        if choice == '1':
            self.config.set('category', 'vanilla')
        elif choice == '2':
            self.config.set('category', 'optifine')
        elif choice == '3':
            self.config.set('category', 'forge')
    
    def select_version(self):
        """Выбор версии"""
        category = self.config.get('category', 'vanilla')
        page = 0
        per_page = 10
        total_versions = len(self.versions.versions)
        total_pages = (total_versions + per_page - 1) // per_page
        
        while True:
            UI.clear()
            UI.header()
            
            category_name = self.categories[category]
            
            title_text = f" {self.t('versions_title')}: {category_name} "
            header_border = "╔" + "═" * 3 + title_text + "═" * (36 - 3 - len(title_text)) + "╗"
            print(c("\n" + header_border, Color.CYAN))
            
            start = page * per_page
            end = min(start + per_page, total_versions)
            keys = list(self.versions.versions.keys())
            
            for i in range(start, end):
                key = keys[i]
                display_name = self.versions.get_display_name(key, category)
                version_id = self.versions.get_version_id(key, category)
                
                installed = self.check_version_installed(version_id)
                icon = c("✓", Color.GREEN) if installed else c("✗", Color.RED)
                
                num = i - start + 1
                text = f"{icon} {display_name}"
                item_str = f" {num}. {text}"
                padding = 36 - visible_len(item_str)
                if padding < 0:
                    padding = 0
                print(c("║", Color.CYAN) + item_str + " " * padding + c("║", Color.CYAN))
            
            print(c("╠" + "═" * 36 + "╣", Color.CYAN))
            
            page_text = f" {self.t('page')} {page + 1}/{total_pages}"
            padding = 36 - visible_len(page_text)
            print(c("║", Color.CYAN) + page_text + " " * padding + c("║", Color.CYAN))
            
            if page > 0:
                p_text = c(" p", Color.YELLOW) + f" - {self.t('prev_page')[4:]}"
                padding = 36 - visible_len(p_text)
                print(c("║", Color.CYAN) + p_text + " " * padding + c("║", Color.CYAN))
            if page < total_pages - 1:
                n_text = c(" n", Color.YELLOW) + f" - {self.t('next_page')[4:]}"
                padding = 36 - visible_len(n_text)
                print(c("║", Color.CYAN) + n_text + " " * padding + c("║", Color.CYAN))
            
            back_text = f" 0 - {self.t('back')}"
            padding = 36 - visible_len(back_text)
            print(c("║", Color.CYAN) + back_text + " " * padding + c("║", Color.CYAN))
            print(c("╚" + "═" * 36 + "╝", Color.CYAN))
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '0':
                break
            elif choice.lower() == 'n' and page < total_pages - 1:
                page += 1
            elif choice.lower() == 'p' and page > 0:
                page -= 1
            else:
                try:
                    num = int(choice)
                    if 1 <= num <= (end - start):
                        idx = start + num - 1
                        key = keys[idx]
                        self.config.set('version', key)
                        
                        display_name = self.versions.get_display_name(key, category)
                        UI.success(f"{self.t('version_selected')}: {display_name}")
                        UI.press_enter()
                        break
                except:
                    pass
    
    def download_menu(self):
        """Меню загрузки"""
        category = self.config.get('category', 'vanilla')
        page = 0
        per_page = 10
        total_versions = len(self.versions.versions)
        total_pages = (total_versions + per_page - 1) // per_page
        
        while True:
            UI.clear()
            UI.header()
            
            category_name = self.categories[category]
            
            title_text = f" {self.t('download_title')}: {category_name} "
            header_border = "╔" + "═" * 3 + title_text + "═" * (36 - 3 - len(title_text)) + "╗"
            print(c("\n" + header_border, Color.CYAN))
            
            start = page * per_page
            end = min(start + per_page, total_versions)
            keys = list(self.versions.versions.keys())
            
            for i in range(start, end):
                key = keys[i]
                display_name = self.versions.get_display_name(key, category)
                version_id = self.versions.get_version_id(key, category)
                
                installed = self.check_version_installed(version_id)
                icon = c("✓", Color.GREEN) if installed else c("✗", Color.RED)
                
                num = i - start + 1
                text = f"{icon} {display_name}"
                item_str = f" {num}. {text}"
                padding = 36 - visible_len(item_str)
                if padding < 0:
                    padding = 0
                print(c("║", Color.CYAN) + item_str + " " * padding + c("║", Color.CYAN))
            
            print(c("╠" + "═" * 36 + "╣", Color.CYAN))
            
            page_text = f" {self.t('page')} {page + 1}/{total_pages}"
            padding = 36 - visible_len(page_text)
            print(c("║", Color.CYAN) + page_text + " " * padding + c("║", Color.CYAN))
            
            if page > 0:
                p_text = c(" p", Color.YELLOW) + f" - {self.t('prev_page')[4:]}"
                padding = 36 - visible_len(p_text)
                print(c("║", Color.CYAN) + p_text + " " * padding + c("║", Color.CYAN))
            if page < total_pages - 1:
                n_text = c(" n", Color.YELLOW) + f" - {self.t('next_page')[4:]}"
                padding = 36 - visible_len(n_text)
                print(c("║", Color.CYAN) + n_text + " " * padding + c("║", Color.CYAN))
            
            back_text = f" 0 - {self.t('back')}"
            padding = 36 - visible_len(back_text)
            print(c("║", Color.CYAN) + back_text + " " * padding + c("║", Color.CYAN))
            print(c("╚" + "═" * 36 + "╝", Color.CYAN))
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '0':
                break
            elif choice.lower() == 'n' and page < total_pages - 1:
                page += 1
            elif choice.lower() == 'p' and page > 0:
                page -= 1
            else:
                try:
                    num = int(choice)
                    if 1 <= num <= (end - start):
                        idx = start + num - 1
                        key = keys[idx]
                        
                        display_name = self.versions.get_display_name(key, category)
                        version_id = self.versions.get_version_id(key, category)
                        base_version = self.versions.get_base_version(version_id)
                        
                        if self.check_version_installed(version_id):
                            UI.warning(f"{self.t('already_installed')}: {display_name}")
                            UI.press_enter()
                            continue
                        
                        if self.download_version(base_version, display_name):
                            # Для OptiFine/Forge
                            if category in ['optifine', 'forge']:
                                print(c(f"\n⏳ {self.t('autoinstall')} {category}...", Color.YELLOW))
                                UI.info(self.t("in_development"))
                                UI.info(self.t("vanilla_downloaded"))
                        
                        UI.press_enter()
                        break
                except:
                    pass
    
    def accounts_menu(self):
        """Меню аккаунтов"""
        while True:
            UI.clear()
            UI.header()
            
            UI.box_start(self.t("accounts_title"))
            UI.box_item("1", self.t("add"))
            UI.box_item("2", self.t("remove"))
            UI.box_item("3", self.t("switch"))
            UI.box_item("4", self.t("list"))
            UI.box_item("0", self.t("back"))
            UI.box_end()
            
            print(c(f"\n{self.t('current_account')}", Color.CYAN) + c(self.accounts.get_current_nickname(), Color.BRIGHT_GREEN))
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '1':
                self.add_account()
            elif choice == '2':
                self.remove_account()
            elif choice == '3':
                self.switch_account()
            elif choice == '4':
                self.list_accounts()
            elif choice == '0':
                break
    
    def add_account(self):
        """Добавить аккаунт"""
        UI.clear()
        print(c(self.t("add_account_header"), Color.CYAN))
        
        nickname = UI.input_prompt(self.t("nickname"))
        
        if nickname.strip():
            success, msg = self.accounts.add(nickname.strip())
            if success:
                UI.success(f"{self.t('added')}: {nickname}")
            else:
                UI.error(self.t("invalid_choice") if "существует" in msg else msg)
        
        UI.press_enter()
    
    def remove_account(self):
        """Удалить аккаунт"""
        if len(self.accounts.accounts) <= 1:
            UI.clear()
            UI.error(self.t("cannot_delete_last"))
            UI.press_enter()
            return
        
        UI.clear()
        print(c(self.t("remove_account_header") + "\n", Color.CYAN))
        
        for i, acc in enumerate(self.accounts.accounts, 1):
            current = c("⭐", Color.YELLOW) if acc == self.accounts.current else "  "
            print(f"{current} {i}. {acc['nickname']}")
        
        print(f"\n0. {self.t('back')}")
        
        choice = UI.input_prompt(self.t("number"))
        
        try:
            idx = int(choice)
            if idx == 0:
                return
            if 1 <= idx <= len(self.accounts.accounts):
                nickname = self.accounts.accounts[idx-1]['nickname']
                success, msg = self.accounts.remove(nickname)
                if success:
                    UI.success(f"{self.t('removed')}: {nickname}")
                else:
                    UI.error(msg)
        except:
            UI.error(self.t("invalid_choice"))
        
        UI.press_enter()
    
    def switch_account(self):
        """Переключить аккаунт"""
        if not self.accounts.accounts:
            UI.clear()
            UI.error(self.t("no_accounts"))
            UI.press_enter()
            return
        
        UI.clear()
        print(c(self.t("switch_account_header") + "\n", Color.CYAN))
        
        for i, acc in enumerate(self.accounts.accounts, 1):
            current = c("⭐", Color.YELLOW) if acc == self.accounts.current else "  "
            print(f"{current} {i}. {acc['nickname']}")
        
        print(f"\n0. {self.t('back')}")
        
        choice = UI.input_prompt(self.t("number"))
        
        try:
            idx = int(choice)
            if idx == 0:
                return
            if 1 <= idx <= len(self.accounts.accounts):
                nickname = self.accounts.accounts[idx-1]['nickname']
                success, msg = self.accounts.switch(nickname)
                if success:
                    UI.success(f"{self.t('switched')}: {nickname}")
                else:
                    UI.error(msg)
        except:
            UI.error(self.t("invalid_choice"))
        
        UI.press_enter()
    
    def list_accounts(self):
        """Список аккаунтов"""
        UI.clear()
        print(c("╔═══════════════════════════════╗", Color.CYAN))
        print(c("║", Color.CYAN) + c(self.t("accounts_list_header"), Color.BRIGHT_MAGENTA) + " " * (31 - visible_len(self.t("accounts_list_header"))) + c("║", Color.CYAN))
        print(c("╚═══════════════════════════════╝\n", Color.CYAN))
        
        if not self.accounts.accounts:
            UI.error(self.t("no_accounts"))
        else:
            for i, acc in enumerate(self.accounts.accounts, 1):
                current = c("⭐", Color.YELLOW) if acc == self.accounts.current else "  "
                name = c(acc['nickname'], Color.BRIGHT_CYAN)
                print(f"{current} {i}. {name}")
        
        UI.press_enter()
    
    def settings_menu(self):
        """Настройки"""
        while True:
            UI.clear()
            UI.header()
            
            UI.box_start(self.t("settings"))
            UI.box_item("1", self.t("change_ram"))
            UI.box_item("2", self.t("info"))
            UI.box_item("3", self.t("social"))
            UI.box_item("4", self.t("change_lang"))
            UI.box_item("0", self.t("back"))
            UI.box_end()
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '1':
                self.change_ram()
            elif choice == '2':
                self.show_info()
            elif choice == '3':
                self.show_social()
            elif choice == '4':
                self.change_lang_menu()
            elif choice == '0':
                break
    
    def change_lang_menu(self):
        """Меню смены языка"""
        while True:
            UI.clear()
            UI.header()
            
            title = self.t("change_lang_header")
            header = "╔" + "═" * 3 + title + "═" * (38 - 3 - len(title)) + "╗"
            print(c(header, Color.CYAN))
            
            line1 = " 1. Русский (Russian)"
            print(c("║", Color.CYAN) + line1 + " " * (38 - visible_len(line1)) + c("║", Color.CYAN))
            
            line2 = " 2. English"
            print(c("║", Color.CYAN) + line2 + " " * (38 - visible_len(line2)) + c("║", Color.CYAN))
            
            line_back = f" 0. {self.t('back')}"
            print(c("║", Color.CYAN) + line_back + " " * (38 - visible_len(line_back)) + c("║", Color.CYAN))
            
            print(c("╚" + "═" * 38 + "╝", Color.CYAN))
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '1':
                self.config.set('language', 'ru')
                UI.lang = 'ru'
                UI.success(self.t("lang_changed"))
                UI.press_enter()
                break
            elif choice == '2':
                self.config.set('language', 'en')
                UI.lang = 'en'
                UI.success(self.t("lang_changed"))
                UI.press_enter()
                break
            elif choice == '0':
                break

    def change_ram(self):
        """Изменить RAM"""
        UI.clear()
        UI.header()
        
        ram_min = self.config.get('ram_min', 2)
        ram_max = self.config.get('ram_max', 4)
        
        print(c(f"\n{self.t('current_ram_info')}: {ram_min}-{ram_max} {self.t('gb')}", Color.CYAN))
        
        try:
            new_min = UI.input_prompt(self.t("min_ram"))
            new_max = UI.input_prompt(self.t("max_ram"))
            
            ram_min = int(new_min) if new_min else ram_min
            ram_max = int(new_max) if new_max else ram_max
            
            if ram_min > ram_max:
                ram_min, ram_max = ram_max, ram_min
            
            self.config.set('ram_min', ram_min)
            self.config.set('ram_max', ram_max)
            
            UI.success(f"{self.t('ram_changed')}: {ram_min}-{ram_max} {self.t('gb')}")
        except ValueError:
            UI.error(self.t("invalid_number"))
        
        UI.press_enter()
    
    def show_info(self):
        """Информация"""
        UI.clear()
        UI.header()
        
        print(c("\n╔════════════════════════════════════════╗", Color.CYAN))
        print(c("║", Color.CYAN) + c(self.t("info_header"), Color.BRIGHT_MAGENTA) + " " * (40 - visible_len(self.t("info_header"))) + c("║", Color.CYAN))
        print(c("╚════════════════════════════════════════╝\n", Color.CYAN))
        
        category = self.config.get('category', 'vanilla')
        
        # Подсчёт установленных версий
        installed = 0
        for key in self.versions.versions.keys():
            version_id = self.versions.get_version_id(key, category)
            if self.check_version_installed(version_id):
                installed += 1
        
        total = len(self.versions.versions)
        
        print(f"📁 {c(self.t('path') + ':', Color.CYAN)} {self.base_dir}")
        print(f"🎮 {c(self.t('game') + ':', Color.CYAN)} {self.minecraft_dir}")
        print(f"💾 {c(self.t('current_ram') + ':', Color.CYAN)} {self.config.get('ram_min', 2)}-{self.config.get('ram_max', 4)} {self.t('gb')}")
        print(f"👤 {c(self.t('current_account') + ':', Color.CYAN)} {self.accounts.get_current_nickname()}")
        print(f"📂 {c(self.t('current_category') + ':', Color.CYAN)} {self.categories[category]}")
        print(f"📦 {c(self.t('current_version') + ':', Color.CYAN)} {installed}/{total}")
        
        java_path = self.find_java()
        java_status = c(self.t("found"), Color.GREEN) if java_path else c(self.t("not_found"), Color.RED)
        print(f"☕ {c(self.t('java') + ':', Color.CYAN)} {java_status}")
        
        mll_status = c(self.t("installed"), Color.GREEN) if USE_MLL else c(self.t("not_installed_status"), Color.RED)
        print(f"📚 {c('minecraft-launcher-lib:', Color.CYAN)} {mll_status}")
        
        UI.press_enter()
    
    def show_social(self):
        """Социальные сети"""
        UI.clear()
        UI.header()
        UI.social_links()
        
        print(c("\n╔════════════════════════════════════════╗", Color.CYAN))
        print(c("║", Color.CYAN) + "  " + c(self.t("where_links"), Color.BRIGHT_YELLOW) + " " * (38 - visible_len(self.t("where_links")) - 2) + c("║", Color.CYAN))
        print(c("╚" + "═" * 40 + "╝\n", Color.CYAN))
        
        UI.info(self.t("tiktok_info"))
        UI.info(self.t("tg_info"))
        UI.info(self.t("yt_info"))
        UI.info(self.t("github_info"))
        UI.info(self.t("discord_info"))
        UI.info(self.t("wexlor_info"))
        UI.press_enter()
    
    def main_menu(self):
        """Главное меню"""
        while True:
            UI.clear()
            UI.header()
            
            UI.box_start(self.t("main_menu_title"))
            UI.box_item("1", self.t("select_category"))
            UI.box_item("2", self.t("select_version"))
            UI.box_item("3", self.t("download_version"))
            UI.box_item("4", self.t("manage_accounts"))
            UI.box_item("5", self.t("launch_minecraft"))
            UI.box_item("6", self.t("settings"))
            UI.box_item("0", self.t("exit"))
            UI.box_end()
            
            # Информация
            category = self.config.get('category', 'vanilla')
            key = self.config.get('version', '2')
            version_name = self.versions.get_display_name(key, category)
            version_id = self.versions.get_version_id(key, category)
            installed = self.check_version_installed(version_id)
            
            status_icon = c("✓", Color.GREEN) if installed else c("✗", Color.RED)
            
            print(c(f"\n👤 {self.t('current_account')}", Color.CYAN) + c(self.accounts.get_current_nickname(), Color.BRIGHT_GREEN))
            print(c(f"📂 {self.t('current_category')}", Color.CYAN) + c(self.categories[category], Color.BRIGHT_YELLOW))
            print(c(f"🎮 {self.t('current_version')}", Color.CYAN) + f"{status_icon} {c(version_name, Color.BRIGHT_WHITE)}")
            print(c(f"💾 {self.t('current_ram')}", Color.CYAN) + c(f"{self.config.get('ram_min', 2)}-{self.config.get('ram_max', 4)} {self.t('gb')}", Color.BRIGHT_CYAN))
            
            choice = UI.input_prompt(self.t("your_choice"))
            
            if choice == '1':
                self.select_category()
            elif choice == '2':
                self.select_version()
            elif choice == '3':
                self.download_menu()
            elif choice == '4':
                self.accounts_menu()
            elif choice == '5':
                self.launch_minecraft()
            elif choice == '6':
                self.settings_menu()
            elif choice == '0':
                UI.clear()
                print(c(f"\n{self.t('goodbye')}", Color.BRIGHT_CYAN))
                print(c("VoidLauncher v0.5 beta by Vitek91130\n", Color.BRIGHT_YELLOW))
                sys.exit(0)
    
    def run(self):
        """Запуск лаунчера"""
        # Проверка библиотеки
        if not USE_MLL:
            UI.clear()
            UI.header()
            UI.warning(self.t("mll_not_installed_warn"))
            UI.info(self.t("mll_not_installed_info"))
            UI.info(self.t("mll_not_installed_install"))
            UI.press_enter()
        
        self.main_menu()


if __name__ == "__main__":
    try:
        launcher = VoidLauncher()
        # Initialize UI language from configuration
        UI.lang = launcher.config.get('language', 'ru')
        launcher.run()
    except KeyboardInterrupt:
        print(c("\n\n👋 Выход... / Exiting...", Color.BRIGHT_CYAN))
        print(c("VoidLauncher v0.5 beta by Vitek91130\n", Color.BRIGHT_YELLOW))
        sys.exit(0)
    except Exception as e:
        print(c(f"\n✗ Критическая ошибка / Critical error: {e}", Color.RED))
        input(c("\nНажмите Enter... / Press Enter...", Color.BRIGHT_BLACK))
        sys.exit(1)
