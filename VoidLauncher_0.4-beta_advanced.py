#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VoidLauncher v0.4-beta by Vitek91130
Professional Minecraft Launcher with Categories
"""

import os
import sys
import json
import subprocess
import platform
from pathlib import Path
from datetime import datetime

# Попытка импорта minecraft_launcher_lib
try:
    import minecraft_launcher_lib as mll
    USE_MLL = True
except ImportError:
    USE_MLL = False
    print("⚠️  minecraft-launcher-lib не установлен.")
    print("📦 Для полного функционала выполните:")
    print("   pip install minecraft-launcher-lib")
    print("\n⏳ Работа продолжится в ограниченном режиме...\n")


class AccountManager:
    """Менеджер аккаунтов"""
    
    def __init__(self, accounts_file):
        self.accounts_file = accounts_file
        self.accounts = []
        self.current_account = None
        self.load_accounts()
    
    def load_accounts(self):
        """Загрузка аккаунтов"""
        try:
            if os.path.exists(self.accounts_file):
                with open(self.accounts_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.accounts = data.get('accounts', [])
                    current_nick = data.get('current_account')
                    
                    if current_nick and self.accounts:
                        for acc in self.accounts:
                            if acc['nickname'] == current_nick:
                                self.current_account = acc
                                break
                    
                    if not self.current_account and self.accounts:
                        self.current_account = self.accounts[0]
        except:
            self.accounts = []
    
    def save_accounts(self):
        """Сохранение аккаунтов"""
        try:
            data = {
                'accounts': self.accounts,
                'current_account': self.current_account['nickname'] if self.current_account else None
            }
            with open(self.accounts_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
    
    def add_account(self, nickname):
        """Добавить аккаунт"""
        for acc in self.accounts:
            if acc['nickname'] == nickname:
                return False, "Аккаунт уже существует"
        
        account = {
            'nickname': nickname,
            'created': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            'uuid': '',
            'last_used': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        
        self.accounts.append(account)
        self.current_account = account
        self.save_accounts()
        return True, "Аккаунт добавлен"
    
    def remove_account(self, nickname):
        """Удалить аккаунт"""
        for i, acc in enumerate(self.accounts):
            if acc['nickname'] == nickname:
                self.accounts.pop(i)
                
                if self.current_account and self.current_account['nickname'] == nickname:
                    self.current_account = self.accounts[0] if self.accounts else None
                
                self.save_accounts()
                return True, "Аккаунт удалён"
        
        return False, "Аккаунт не найден"
    
    def switch_account(self, nickname):
        """Переключить аккаунт"""
        for acc in self.accounts:
            if acc['nickname'] == nickname:
                acc['last_used'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                self.current_account = acc
                self.save_accounts()
                return True, "Аккаунт переключён"
        
        return False, "Аккаунт не найден"
    
    def get_current_nickname(self):
        """Получить текущий ник"""
        if self.current_account:
            return self.current_account['nickname']
        return "Player"


class VoidLauncher:
    def __init__(self):
        # Определяем директорию для VoidLauncher
        if platform.system() == "Windows":
            # %AppData%/.voidlauncher
            appdata = os.getenv('APPDATA')
            self.launcher_dir = os.path.join(appdata, '.voidlauncher')
        else:
            # Linux/Mac: ~/.voidlauncher
            home = os.path.expanduser("~")
            self.launcher_dir = os.path.join(home, '.voidlauncher')
        
        # Создаём все необходимые директории
        os.makedirs(self.launcher_dir, exist_ok=True)
        
        # Файлы конфигурации в launcher_dir
        self.config_file = os.path.join(self.launcher_dir, "launcher_config.json")
        self.accounts_file = os.path.join(self.launcher_dir, "accounts.json")
        
        # Папка с игрой
        self.minecraft_dir = os.path.join(self.launcher_dir, "minecraft")
        os.makedirs(self.minecraft_dir, exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "versions"), exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "libraries"), exist_ok=True)
        os.makedirs(os.path.join(self.minecraft_dir, "assets"), exist_ok=True)
        
        self.lang = "ru"
        self.ram_min = 2
        self.ram_max = 4
        
        # Менеджер аккаунтов
        self.account_manager = AccountManager(self.accounts_file)
        
        # Категории версий
        self.categories = {
            "vanilla": "Vanilla",
            "optifine": "OptiFine", 
            "forge": "Forge"
        }
        
        # Текущая категория
        self.current_category = "vanilla"
        
        # Базовые версии (22 версии)
        base_versions = [
            ("1", "1.7.10"),
            ("2", "1.8.9"),
            ("3", "1.9.4"),
            ("4", "1.10.2"),
            ("5", "1.11.2"),
            ("6", "1.12.2"),
            ("7", "1.13.2"),
            ("8", "1.14.4"),
            ("9", "1.15.2"),
            ("10", "1.16.5"),
            ("11", "1.17.1"),
            ("12", "1.18.2"),
            ("13", "1.19.2"),
            ("14", "1.19.4"),
            ("15", "1.20.1"),
            ("16", "1.20.2"),
            ("17", "1.20.4"),
            ("18", "1.20.6"),
            ("19", "1.21"),
            ("20", "1.21.1"),
            ("21", "1.21.4"),
            ("22", "1.21.5"),
        ]
        
        # Все версии по категориям (по 22 версии в каждой)
        self.minecraft_versions = {
            "vanilla": {},
            "optifine": {},
            "forge": {}
        }
        
        # Заполняем все категории одинаковыми версиями
        for key, version in base_versions:
            self.minecraft_versions["vanilla"][key] = {
                "name": f"Minecraft {version}",
                "version": version
            }
            self.minecraft_versions["optifine"][key] = {
                "name": f"OptiFine {version}",
                "version": f"{version}-optifine"
            }
            self.minecraft_versions["forge"][key] = {
                "name": f"Forge {version}",
                "version": f"{version}-forge"
            }
        
        self.translations = {
            "ru": {
                "welcome": "╔════════════════════════════════════════════╗\n║      🌌 VoidLauncher v0.4 beta 🌌         ║\n║           by Vitek91130                    ║\n╚════════════════════════════════════════════╝",
                "beta_warning": "⚠️  BETA версия - возможны ошибки",
                "choose_lang": "Выберите язык / Choose language:",
                "lang_ru": "1. Русский",
                "lang_en": "2. English",
                "main_menu": "\n╔══════════ VoidLauncher ══════════╗\n║        Главное меню              ║\n╠══════════════════════════════════╣",
                "select_category": "║ 1. Выбрать категорию             ║",
                "select_version": "║ 2. Выбрать версию                ║",
                "download_version": "║ 3. Скачать версию                ║",
                "manage_accounts": "║ 4. Управление аккаунтами         ║",
                "launch": "║ 5. Запустить Minecraft           ║",
                "settings": "║ 6. Настройки                     ║",
                "exit": "║ 7. Выход                         ║",
                "menu_footer": "╚══════════════════════════════════╝",
                "choice": "\n► Ваш выбор: ",
                "current_account": "Аккаунт: ",
                "current_category": "Категория: ",
                "current_version": "Версия: ",
                "category_menu": "\n╔══════ ВЫБОР КАТЕГОРИИ ══════╗",
                "category_vanilla": "║ 1. Vanilla (чистый MC)      ║",
                "category_optifine": "║ 2. OptiFine (оптимизация)   ║",
                "category_forge": "║ 3. Forge (моды)             ║",
                "category_footer": "╚═════════════════════════════╝",
                "select_mc_version": "\n╔═══ Версии: {category} ═══╗",
                "version_selected": "✓ Выбрана: ",
                "launching": "\n╔════════════════════════════════════════╗\n║       VoidLauncher - Запуск            ║\n╚════════════════════════════════════════╝",
                "downloading": "\n╔════════════════════════════════════════╗\n║    VoidLauncher - Загрузка             ║\n╚════════════════════════════════════════╝",
                "error": "✗ Ошибка: ",
                "invalid_choice": "✗ Неверный выбор!",
                "press_enter": "\nНажмите Enter...",
                "ram_allocation": "RAM: ",
                "settings_menu": "\n╔════ НАСТРОЙКИ ════╗",
                "change_lang": "║ 1. Язык           ║",
                "change_ram": "║ 2. RAM            ║",
                "show_info": "║ 3. Информация     ║",
                "back": "║ 4. Назад          ║",
                "settings_footer": "╚═══════════════════╝",
                "gb": "ГБ",
                "enter_ram_min": "Минимум RAM (ГБ): ",
                "enter_ram_max": "Максимум RAM (ГБ): ",
                "ram_changed": "✓ RAM изменён: ",
                "downloading_version": "⏳ Загрузка",
                "download_complete": "✓ Загрузка завершена!",
                "download_failed": "✗ Ошибка загрузки!",
                "checking_version": "⏳ Проверка...",
                "version_not_found": "✗ Не установлена!",
                "version_exists": "✓",
                "version_missing": "✗",
                "download_prompt": "Скачать? (y/n): ",
                "mc_console": "\n╔════════════════════════════════════════╗\n║     VoidLauncher - Консоль MC          ║\n╚════════════════════════════════════════╝",
                "mc_started": "✓ Minecraft запущен!",
                "mc_closed": "\n╔════════════════════════════════════════╗\n║     VoidLauncher - MC Закрыт           ║\n╚════════════════════════════════════════╝",
                "accounts_menu": "\n╔═══ АККАУНТЫ ═══╗",
                "add_account": "║ 1. Добавить     ║",
                "remove_account": "║ 2. Удалить      ║",
                "switch_account": "║ 3. Переключить  ║",
                "list_accounts": "║ 4. Список       ║",
                "accounts_footer": "╚═════════════════╝",
                "enter_nickname": "Никнейм: ",
                "account_added": "✓ Добавлен: ",
                "account_removed": "✓ Удалён: ",
                "account_switched": "✓ Переключено: ",
                "account_exists": "✗ Уже есть!",
                "account_not_found": "✗ Не найден!",
                "select_account": "Номер: ",
                "no_accounts": "✗ Нет аккаунтов!",
                "cannot_delete_last": "✗ Нельзя удалить последний!",
                "page": "Стр",
                "next_page": "n - След. стр.",
                "prev_page": "p - Пред. стр.",
            },
            "en": {
                "welcome": "╔════════════════════════════════════════════╗\n║      🌌 VoidLauncher v0.4 beta 🌌         ║\n║           by Vitek91130                    ║\n╚════════════════════════════════════════════╝",
                "beta_warning": "⚠️  BETA version - bugs possible",
                "choose_lang": "Choose language / Выберите язык:",
                "lang_ru": "1. Русский",
                "lang_en": "2. English",
                "main_menu": "\n╔══════════ VoidLauncher ══════════╗\n║          Main Menu               ║\n╠══════════════════════════════════╣",
                "select_category": "║ 1. Select category               ║",
                "select_version": "║ 2. Select version                ║",
                "download_version": "║ 3. Download version              ║",
                "manage_accounts": "║ 4. Manage accounts               ║",
                "launch": "║ 5. Launch Minecraft              ║",
                "settings": "║ 6. Settings                      ║",
                "exit": "║ 7. Exit                          ║",
                "menu_footer": "╚══════════════════════════════════╝",
                "choice": "\n► Your choice: ",
                "current_account": "Account: ",
                "current_category": "Category: ",
                "current_version": "Version: ",
                "category_menu": "\n╔══════ SELECT CATEGORY ══════╗",
                "category_vanilla": "║ 1. Vanilla (pure MC)        ║",
                "category_optifine": "║ 2. OptiFine (optimization)  ║",
                "category_forge": "║ 3. Forge (mods)             ║",
                "category_footer": "╚═════════════════════════════╝",
                "select_mc_version": "\n╔═══ Versions: {category} ═══╗",
                "version_selected": "✓ Selected: ",
                "launching": "\n╔════════════════════════════════════════╗\n║       VoidLauncher - Starting          ║\n╚════════════════════════════════════════╝",
                "downloading": "\n╔════════════════════════════════════════╗\n║    VoidLauncher - Downloading          ║\n╚════════════════════════════════════════╝",
                "error": "✗ Error: ",
                "invalid_choice": "✗ Invalid!",
                "press_enter": "\nPress Enter...",
                "ram_allocation": "RAM: ",
                "settings_menu": "\n╔═══ SETTINGS ═══╗",
                "change_lang": "║ 1. Language    ║",
                "change_ram": "║ 2. RAM         ║",
                "show_info": "║ 3. Info        ║",
                "back": "║ 4. Back        ║",
                "settings_footer": "╚════════════════╝",
                "gb": "GB",
                "enter_ram_min": "Min RAM (GB): ",
                "enter_ram_max": "Max RAM (GB): ",
                "ram_changed": "✓ RAM changed: ",
                "downloading_version": "⏳ Downloading",
                "download_complete": "✓ Complete!",
                "download_failed": "✗ Failed!",
                "checking_version": "⏳ Checking...",
                "version_not_found": "✗ Not installed!",
                "version_exists": "✓",
                "version_missing": "✗",
                "download_prompt": "Download? (y/n): ",
                "mc_console": "\n╔════════════════════════════════════════╗\n║     VoidLauncher - MC Console          ║\n╚════════════════════════════════════════╝",
                "mc_started": "✓ Minecraft started!",
                "mc_closed": "\n╔════════════════════════════════════════╗\n║     VoidLauncher - MC Closed           ║\n╚════════════════════════════════════════╝",
                "accounts_menu": "\n╔═══ ACCOUNTS ═══╗",
                "add_account": "║ 1. Add         ║",
                "remove_account": "║ 2. Remove      ║",
                "switch_account": "║ 3. Switch      ║",
                "list_accounts": "║ 4. List        ║",
                "accounts_footer": "╚════════════════╝",
                "enter_nickname": "Nickname: ",
                "account_added": "✓ Added: ",
                "account_removed": "✓ Removed: ",
                "account_switched": "✓ Switched: ",
                "account_exists": "✗ Exists!",
                "account_not_found": "✗ Not found!",
                "select_account": "Number: ",
                "no_accounts": "✗ No accounts!",
                "cannot_delete_last": "✗ Can't delete last!",
                "page": "Page",
                "next_page": "n - Next page",
                "prev_page": "p - Prev page",
            }
        }
        
        self.load_config()
    
    def t(self, key):
        """Получить перевод"""
        return self.translations[self.lang].get(key, key)
    
    def clear_screen(self):
        """Очистка экрана"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def load_config(self):
        """Загрузка конфигурации"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    config = json.load(f)
                    self.lang = config.get('language', 'ru')
                    self.selected_version = config.get('version', '2')
                    self.current_category = config.get('category', 'vanilla')
                    self.ram_min = config.get('ram_min', 2)
                    self.ram_max = config.get('ram_max', 4)
            else:
                self.selected_version = '2'
                self.current_category = 'vanilla'
        except:
            self.selected_version = '2'
            self.current_category = 'vanilla'
    
    def save_config(self):
        """Сохранение конфигурации"""
        try:
            config = {
                'language': self.lang,
                'version': self.selected_version,
                'category': self.current_category,
                'ram_min': self.ram_min,
                'ram_max': self.ram_max
            }
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(config, f, ensure_ascii=False, indent=4)
        except Exception as e:
            print(f"Save error: {e}")
    
    def choose_language(self):
        """Выбор языка"""
        self.clear_screen()
        print(self.t("welcome"))
        print(f"\n{self.t('choose_lang')}")
        print(self.t("lang_ru"))
        print(self.t("lang_en"))
        
        choice = input(f"\n{self.t('choice')}")
        
        if choice == '1':
            self.lang = 'ru'
        elif choice == '2':
            self.lang = 'en'
        
        self.save_config()
    
    def select_category(self):
        """Выбор категории"""
        self.clear_screen()
        print(self.t("category_menu"))
        print(self.t("category_vanilla"))
        print(self.t("category_optifine"))
        print(self.t("category_forge"))
        print(f"║ 0. {self.t('back'):<27} ║")
        print(self.t("category_footer"))
        
        choice = input(f"\n{self.t('choice')}")
        
        if choice == '1':
            self.current_category = 'vanilla'
            self.save_config()
        elif choice == '2':
            self.current_category = 'optifine'
            self.save_config()
        elif choice == '3':
            self.current_category = 'forge'
            self.save_config()
    
    def manage_accounts_menu(self):
        """Меню аккаунтов"""
        while True:
            self.clear_screen()
            print(self.t("welcome"))
            print(f"{self.t('beta_warning')}\n")
            print(self.t("accounts_menu"))
            print(self.t("add_account"))
            print(self.t("remove_account"))
            print(self.t("switch_account"))
            print(self.t("list_accounts"))
            print(f"║ 5. {self.t('back'):<12} ║")
            print(self.t("accounts_footer"))
            
            print(f"\n{self.t('current_account')}{self.account_manager.get_current_nickname()}")
            
            choice = input(f"{self.t('choice')}")
            
            if choice == '1':
                self.add_account()
            elif choice == '2':
                self.remove_account()
            elif choice == '3':
                self.switch_account()
            elif choice == '4':
                self.list_accounts()
            elif choice == '5':
                break
            else:
                print(self.t("invalid_choice"))
                input(f"{self.t('press_enter')}")
    
    def add_account(self):
        """Добавить аккаунт"""
        self.clear_screen()
        print("╔═══ ДОБАВИТЬ АККАУНТ ═══╗\n")
        nickname = input(self.t("enter_nickname"))
        
        if nickname.strip():
            success, message = self.account_manager.add_account(nickname.strip())
            if success:
                print(f"\n{self.t('account_added')}{nickname}")
            else:
                print(f"\n{self.t('account_exists')}")
        
        input(f"\n{self.t('press_enter')}")
    
    def remove_account(self):
        """Удалить аккаунт"""
        if len(self.account_manager.accounts) <= 1:
            self.clear_screen()
            print(f"\n{self.t('cannot_delete_last')}")
            input(f"{self.t('press_enter')}")
            return
        
        self.clear_screen()
        print("╔═══ УДАЛИТЬ АККАУНТ ═══╗\n")
        
        for i, acc in enumerate(self.account_manager.accounts, 1):
            current = "⭐" if acc == self.account_manager.current_account else "  "
            print(f"{current} {i}. {acc['nickname']}")
        
        print(f"\n0. {self.t('back')}")
        
        choice = input(f"\n{self.t('select_account')}")
        
        try:
            idx = int(choice)
            if idx == 0:
                return
            if 1 <= idx <= len(self.account_manager.accounts):
                nickname = self.account_manager.accounts[idx-1]['nickname']
                success, message = self.account_manager.remove_account(nickname)
                if success:
                    print(f"\n{self.t('account_removed')}{nickname}")
            else:
                print(f"\n{self.t('invalid_choice')}")
        except:
            print(f"\n{self.t('invalid_choice')}")
        
        input(f"\n{self.t('press_enter')}")
    
    def switch_account(self):
        """Переключить аккаунт"""
        if not self.account_manager.accounts:
            self.clear_screen()
            print(f"\n{self.t('no_accounts')}")
            input(f"{self.t('press_enter')}")
            return
        
        self.clear_screen()
        print("╔═══ ПЕРЕКЛЮЧИТЬ АККАУНТ ═══╗\n")
        
        for i, acc in enumerate(self.account_manager.accounts, 1):
            current = "⭐" if acc == self.account_manager.current_account else "  "
            print(f"{current} {i}. {acc['nickname']}")
        
        print(f"\n0. {self.t('back')}")
        
        choice = input(f"\n{self.t('select_account')}")
        
        try:
            idx = int(choice)
            if idx == 0:
                return
            if 1 <= idx <= len(self.account_manager.accounts):
                nickname = self.account_manager.accounts[idx-1]['nickname']
                success, message = self.account_manager.switch_account(nickname)
                if success:
                    print(f"\n{self.t('account_switched')}{nickname}")
            else:
                print(f"\n{self.t('invalid_choice')}")
        except:
            print(f"\n{self.t('invalid_choice')}")
        
        input(f"\n{self.t('press_enter')}")
    
    def list_accounts(self):
        """Список аккаунтов"""
        self.clear_screen()
        print("╔═══════════════════════════════╗")
        print("║      СПИСОК АККАУНТОВ         ║")
        print("╚═══════════════════════════════╝\n")
        
        if not self.account_manager.accounts:
            print(f"{self.t('no_accounts')}\n")
        else:
            for i, acc in enumerate(self.account_manager.accounts, 1):
                current = "⭐" if acc == self.account_manager.current_account else ""
                print(f"{i}. {acc['nickname']:<20} {current}")
        
        input(f"\n{self.t('press_enter')}")
    
    def select_version(self):
        """Выбор версии с пагинацией"""
        versions = self.minecraft_versions[self.current_category]
        page = 0
        versions_per_page = 10
        total_versions = len(versions)
        total_pages = (total_versions + versions_per_page - 1) // versions_per_page
        
        while True:
            self.clear_screen()
            category_name = self.categories[self.current_category]
            header = self.t("select_mc_version").format(category=category_name)
            print(header)
            
            start_idx = page * versions_per_page
            end_idx = min(start_idx + versions_per_page, total_versions)
            
            version_keys = list(versions.keys())
            for i in range(start_idx, end_idx):
                key = version_keys[i]
                version = versions[key]
                status = self.check_version_installed(version['version'])
                status_icon = "✓" if status else "✗"
                display_num = i - start_idx + 1
                print(f"║ {display_num}. {status_icon} {version['name']:<28} ║")
            
            print("╠" + "═" * 35 + "╣")
            print(f"║ {self.t('page')} {page + 1}/{total_pages}" + " " * (35 - len(f"{self.t('page')} {page + 1}/{total_pages}") - 1) + "║")
            
            if page > 0:
                print(f"║ {self.t('prev_page'):<34} ║")
            if page < total_pages - 1:
                print(f"║ {self.t('next_page'):<34} ║")
            
            print(f"║ 0 - {self.t('back'):<31} ║")
            print("╚" + "═" * 35 + "╝")
            
            choice = input(f"\n{self.t('choice')}")
            
            if choice == '0':
                break
            elif choice.lower() == 'n' and page < total_pages - 1:
                page += 1
            elif choice.lower() == 'p' and page > 0:
                page -= 1
            else:
                try:
                    num = int(choice)
                    if 1 <= num <= (end_idx - start_idx):
                        actual_idx = start_idx + num - 1
                        key = version_keys[actual_idx]
                        self.selected_version = key
                        version_name = versions[key]['name']
                        print(f"\n{self.t('version_selected')}{version_name}")
                        self.save_config()
                        input(f"{self.t('press_enter')}")
                        break
                    else:
                        print(f"\n{self.t('invalid_choice')}")
                        input(f"{self.t('press_enter')}")
                except:
                    print(f"\n{self.t('invalid_choice')}")
                    input(f"{self.t('press_enter')}")
    
    def check_version_installed(self, version):
        """Проверка установки"""
        version_path = os.path.join(self.minecraft_dir, "versions", version)
        version_jar = os.path.join(version_path, f"{version}.jar")
        version_json = os.path.join(version_path, f"{version}.json")
        return os.path.exists(version_jar) and os.path.exists(version_json)
    
    def download_version(self):
        """Скачивание версии"""
        if not USE_MLL:
            self.clear_screen()
            print(f"\n⚠️  Требуется minecraft-launcher-lib")
            print(f"pip install minecraft-launcher-lib\n")
            input(f"{self.t('press_enter')}")
            return
        
        versions = self.minecraft_versions[self.current_category]
        page = 0
        versions_per_page = 10
        total_versions = len(versions)
        total_pages = (total_versions + versions_per_page - 1) // versions_per_page
        
        while True:
            self.clear_screen()
            category_name = self.categories[self.current_category]
            header = self.t("select_mc_version").format(category=category_name)
            print(header)
            
            start_idx = page * versions_per_page
            end_idx = min(start_idx + versions_per_page, total_versions)
            
            version_keys = list(versions.keys())
            for i in range(start_idx, end_idx):
                key = version_keys[i]
                version = versions[key]
                status = self.check_version_installed(version['version'])
                status_icon = "✓" if status else "✗"
                display_num = i - start_idx + 1
                print(f"║ {display_num}. {status_icon} {version['name']:<28} ║")
            
            print("╠" + "═" * 35 + "╣")
            print(f"║ {self.t('page')} {page + 1}/{total_pages}" + " " * (35 - len(f"{self.t('page')} {page + 1}/{total_pages}") - 1) + "║")
            
            if page > 0:
                print(f"║ {self.t('prev_page'):<34} ║")
            if page < total_pages - 1:
                print(f"║ {self.t('next_page'):<34} ║")
            
            print(f"║ 0 - {self.t('back'):<31} ║")
            print("╚" + "═" * 35 + "╝")
            
            choice = input(f"\n{self.t('choice')}")
            
            if choice == '0':
                break
            elif choice.lower() == 'n' and page < total_pages - 1:
                page += 1
            elif choice.lower() == 'p' and page > 0:
                page -= 1
            else:
                try:
                    num = int(choice)
                    if 1 <= num <= (end_idx - start_idx):
                        actual_idx = start_idx + num - 1
                        key = version_keys[actual_idx]
                        version_info = versions[key]
                        version = version_info['version']
                        
                        # Для vanilla используем настоящую версию
                        if self.current_category == 'vanilla':
                            actual_version = version
                        else:
                            # Для optifine/forge используем базовую версию
                            actual_version = version.split('-')[0]
                        
                        if self.check_version_installed(version):
                            print(f"\n{self.t('version_exists')}: {version_info['name']}")
                            input(f"{self.t('press_enter')}")
                            continue
                        
                        self.perform_download(actual_version, version_info['name'])
                        break
                    else:
                        print(f"\n{self.t('invalid_choice')}")
                        input(f"{self.t('press_enter')}")
                except:
                    print(f"\n{self.t('invalid_choice')}")
                    input(f"{self.t('press_enter')}")
    
    def perform_download(self, version, version_name):
        """Выполнить загрузку"""
        self.clear_screen()
        print(self.t("downloading"))
        print(f"\n{self.t('downloading_version')}: {version_name}\n")
        print("─" * 50)
        
        try:
            current_max = 0
            
            def set_status(status):
                print(f"Статус: {status}")
            
            def set_progress(progress):
                nonlocal current_max
                if current_max != progress:
                    current_max = progress
                    bar_length = 40
                    filled = int(bar_length * progress / 100)
                    bar = '█' * filled + '░' * (bar_length - filled)
                    print(f"\r[{bar}] {progress}%", end='', flush=True)
            
            def set_max(new_max):
                nonlocal current_max
                current_max = 0
            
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
            
            print(f"\n\n{self.t('download_complete')}")
            print(f"✓ {version} установлена!")
            
        except Exception as e:
            print(f"\n\n{self.t('download_failed')}")
            print(f"{self.t('error')}{str(e)}")
        
        input(f"\n{self.t('press_enter')}")
    
    def change_ram(self):
        """Изменение RAM"""
        self.clear_screen()
        print(f"{self.t('ram_allocation')}{self.ram_min}-{self.ram_max} {self.t('gb')}")
        
        try:
            ram_min = input(f"\n{self.t('enter_ram_min')}")
            ram_max = input(self.t('enter_ram_max'))
            
            self.ram_min = int(ram_min) if ram_min else 2
            self.ram_max = int(ram_max) if ram_max else 4
            
            if self.ram_min > self.ram_max:
                self.ram_min, self.ram_max = self.ram_max, self.ram_min
            
            self.save_config()
            print(f"\n{self.t('ram_changed')}{self.ram_min}-{self.ram_max} {self.t('gb')}")
        except ValueError:
            print(f"\n{self.t('error')}Неверное число!")
        
        input(f"\n{self.t('press_enter')}")
    
    def show_info(self):
        """Информация"""
        self.clear_screen()
        print("╔════════════════════════════════════════╗")
        print("║   VoidLauncher v0.4 beta - Информация  ║")
        print("║           by Vitek91130                ║")
        print("╚════════════════════════════════════════╝\n")
        
        print(f"📁 Папка: {self.launcher_dir}")
        print(f"🎮 Игра: {self.minecraft_dir}")
        print(f"💾 RAM: {self.ram_min}-{self.ram_max} ГБ")
        print(f"👤 Аккаунт: {self.account_manager.get_current_nickname()}")
        print(f"🌍 Язык: {self.lang.upper()}")
        print(f"📂 Категория: {self.categories[self.current_category]}")
        
        # Подсчёт версий
        installed_count = sum(
            1 for v in self.minecraft_versions[self.current_category].values()
            if self.check_version_installed(v['version'])
        )
        total_count = len(self.minecraft_versions[self.current_category])
        print(f"📦 Версий установлено: {installed_count}/{total_count}")
        
        # Java
        java_path = self.find_java()
        if java_path:
            print(f"☕ Java: ✓ Найдена")
        else:
            print(f"☕ Java: ✗ Не найдена")
        
        print("\n" + "─" * 40)
        input(f"\n{self.t('press_enter')}")
    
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
                'C:\\Program Files\\Java\\jre1.8.0_351\\bin\\java.exe',
                'C:\\Program Files (x86)\\Common Files\\Oracle\\Java\\javapath\\java.exe'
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
    
    def launch_minecraft(self):
        """Запуск Minecraft"""
        self.clear_screen()
        versions = self.minecraft_versions[self.current_category]
        version_info = versions[self.selected_version]
        version = version_info['version']
        
        # Для vanilla используем как есть, для остальных - базовую версию
        if self.current_category == 'vanilla':
            actual_version = version
        else:
            actual_version = version.split('-')[0]
        
        nickname = self.account_manager.get_current_nickname()
        
        print(self.t("launching"))
        print(f"\n{self.t('current_version')}{version_info['name']}")
        print(f"{self.t('current_account')}{nickname}")
        print(f"{self.t('ram_allocation')}{self.ram_min}-{self.ram_max} {self.t('gb')}\n")
        
        if not self.check_version_installed(version):
            print(f"{self.t('version_not_found')}")
            
            if USE_MLL:
                download = input(f"\n{self.t('download_prompt')}")
                if download.lower() in ['y', 'yes', 'д', 'да']:
                    self.perform_download(actual_version, version_info['name'])
                else:
                    input(f"{self.t('press_enter')}")
                    return
            else:
                input(f"\n{self.t('press_enter')}")
                return
        
        java_path = self.find_java()
        
        if not java_path:
            print(f"\n{self.t('error')}Java не найдена!")
            input(f"\n{self.t('press_enter')}")
            return
        
        if USE_MLL:
            try:
                options = {
                    'username': nickname,
                    'uuid': '',
                    'token': '',
                    'jvmArguments': [f'-Xmx{self.ram_max}G', f'-Xms{self.ram_min}G'],
                    'launcherName': "VoidLauncher",
                    'launcherVersion': "0.4-beta"
                }
                
                minecraft_command = mll.command.get_minecraft_command(
                    actual_version,
                    self.minecraft_dir,
                    options
                )
                
                print(f"\n{self.t('mc_console')}")
                print(f"{self.t('mc_started')}\n")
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
                print(self.t("mc_closed"))
                
            except Exception as e:
                print(f"\n{self.t('error')}{e}")
        else:
            print(f"\nТребуется minecraft-launcher-lib")
        
        input(f"\n{self.t('press_enter')}")
    
    def settings_menu(self):
        """Настройки"""
        while True:
            self.clear_screen()
            print(self.t("welcome"))
            print(f"{self.t('beta_warning')}\n")
            print(self.t("settings_menu"))
            print(self.t("change_lang"))
            print(self.t("change_ram"))
            print(self.t("show_info"))
            print(self.t("back"))
            print(self.t("settings_footer"))
            
            choice = input(f"{self.t('choice')}")
            
            if choice == '1':
                self.choose_language()
            elif choice == '2':
                self.change_ram()
            elif choice == '3':
                self.show_info()
            elif choice == '4':
                break
            else:
                print(self.t("invalid_choice"))
                input(f"{self.t('press_enter')}")
    
    def main_menu(self):
        """Главное меню"""
        while True:
            self.clear_screen()
            print(self.t("welcome"))
            print(f"{self.t('beta_warning')}\n")
            print(self.t("main_menu"))
            print(self.t("select_category"))
            print(self.t("select_version"))
            print(self.t("download_version"))
            print(self.t("manage_accounts"))
            print(self.t("launch"))
            print(self.t("settings"))
            print(self.t("exit"))
            print(self.t("menu_footer"))
            
            versions = self.minecraft_versions[self.current_category]
            current_version = versions.get(self.selected_version, versions['1'])['name']
            installed = "✓" if self.check_version_installed(
                versions.get(self.selected_version, versions['1'])['version']
            ) else "✗"
            
            print(f"\n{self.t('current_account')}{self.account_manager.get_current_nickname()}")
            print(f"{self.t('current_category')}{self.categories[self.current_category]}")
            print(f"{self.t('current_version')}{installed} {current_version}")
            print(f"{self.t('ram_allocation')}{self.ram_min}-{self.ram_max} {self.t('gb')}")
            
            choice = input(f"{self.t('choice')}")
            
            if choice == '1':
                self.select_category()
            elif choice == '2':
                self.select_version()
            elif choice == '3':
                self.download_version()
            elif choice == '4':
                self.manage_accounts_menu()
            elif choice == '5':
                self.launch_minecraft()
            elif choice == '6':
                self.settings_menu()
            elif choice == '7':
                self.clear_screen()
                print("\n👋 До свидания! / Goodbye!")
                print("VoidLauncher v0.4 beta by Vitek91130\n")
                sys.exit(0)
            else:
                print(f"\n{self.t('invalid_choice')}")
                input(f"{self.t('press_enter')}")
    
    def run(self):
        """Запуск"""
        if not self.account_manager.accounts:
            self.account_manager.add_account("Player")
        
        if not os.path.exists(self.config_file):
            self.choose_language()
        
        self.main_menu()


if __name__ == "__main__":
    try:
        launcher = VoidLauncher()
        launcher.run()
    except KeyboardInterrupt:
        print("\n\n👋 Выход... / Exiting...")
        print("VoidLauncher v0.4 beta by Vitek91130\n")
        sys.exit(0)
