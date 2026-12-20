# Пошаговая инструкция (Windows)

Все команды выполняются в терминале VS Code (Терминал → Создать терминал), PowerShell.

## Шаг 0. Подготовка
1. Установить Python 3.12 или 3.13 с python.org (галочка «Add python.exe to PATH»). Версию 3.15 для работы не использовать: для неё может не быть готовых сборок pandas и numpy. Установленный 3.15 можно не удалять, окружение создаётся командой `py -3.12 -m venv .venv` (вместо `python -m venv .venv` в шаге 1).
2. Распаковать архив в папку, например `C:\pp`, открыть её в VS Code.

## Шаг 1. Виртуальное окружение и библиотеки
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
pip install xenon
```
На Python 3.15 используются самые свежие версии библиотек (старые версии из архива могут не ставиться), поэтому requirements.txt формируется командой pip freeze. Если какая-то библиотека не устанавливается или radon выдаёт ошибку, установи рядом Python 3.12 и повтори шаги.
Если PowerShell запрещает активацию: `Set-ExecutionPolicy -Scope Process Bypass`.

## Шаг 2. Данные
```
mkdir data
python src/prepare_data.py
```
Появится data/housing.csv (20 640 строк). Скриншот: первые строки файла.

## Шаг 3. Запуск версии «до»
```
python src/pipeline_before.py
```
Скриншот вывода.

## Шаг 4. Метрики Radon (версия «до»)
```
radon cc src/pipeline_before.py -s -a > metrics_before_cc.txt
radon mi src/pipeline_before.py -s > metrics_before_mi.txt
radon raw src/pipeline_before.py > metrics_before_raw.txt
radon hal src/pipeline_before.py > metrics_before_hal.txt
```
Скриншот каждого вывода (type metrics_before_cc.txt). Пришли мне эти 4 файла.

## Шаг 5. Стиль PEP 8, Quality Gate и дубликаты
Стиль (запустить для обеих версий, снять скриншоты):
```
flake8 src/pipeline_before.py
flake8 src/pipeline_after.py
```
В версии «после» длинные строки, если flake8 их найдёт, лучше разбить, пока вывод не станет пустым.

Radon сам Quality Gate не считает. Его роль выполняет xenon (надстройка над Radon):
```
xenon --max-absolute B --max-modules A --max-average A src/pipeline_before.py
xenon --max-absolute B --max-modules A --max-average A src/pipeline_after.py
```
Для «до» ожидается ошибка (gate failed), для «после» вывода нет (gate passed).
Дубликаты кода (pylint ищет дубликаты только между разными файлами, поэтому используется скрипт из проекта):
```
python src/duplicates.py src/pipeline_before.py > dup_before.txt
python src/duplicates.py src/pipeline_after.py > dup_after.txt
```
## Шаг 6. Метрики «после»: те же команды radon для pipeline_after.py (файлы metrics_after_*.txt).
Графики строятся автоматически:
```
radon cc src/pipeline_before.py -j > cc_before.json
radon cc src/pipeline_after.py -j > cc_after.json
radon mi src/pipeline_before.py -j > mi_before.json
radon mi src/pipeline_after.py -j > mi_after.json
python src/make_charts.py
```
Готовые картинки появятся в папке charts, их нужно вставить в отчёт (места помечены).

## Шаг 7. Профилирование
```
python src/profile_run.py before > profile_before.txt
python src/profile_run.py after > profile_after.txt
python src/memory_run.py before
python src/memory_run.py after
```
Скриншоты всех четырёх запусков. Пришли файлы profile_*.txt и числа памяти.

## Шаг 8а. Графики
Впиши свои числа в начало src/make_charts.py и запусти `python src/make_charts.py`: появится папка charts с картинками для отчёта.

## Шаг 8. Сравнение результатов
```
python src/compare.py
```
Скриншот: видно, что исправленные ошибки меняют результаты.

## Шаг 9. Аудит зависимостей
```
pip-audit -r requirements.txt > audit.txt
```
Если найдены уязвимости: обновить версии в requirements.txt (pip-audit подсказывает исправленную версию), снова `pip install -r requirements.txt` и повторить `pip-audit`. Скриншоты «до» и «после». Пришли audit.txt.

## Шаг 10. Git и Pull Request
1. Создать пустой репозиторий на GitHub (без README).
2. В папке проекта (в .gitignore добавить .venv и data/housing.csv):
```
git init
git add src docs requirements.txt GUIDE.md
git rm --cached src/pipeline_after.py  (если файл уже добавлен)
git commit -m "Версия до рефакторинга"
git branch -M main
git remote add origin <ссылка на репозиторий>
git push -u origin main
git checkout -b refactor/quality-gate
```
Сначала в main должна лежать только версия «до» (pipeline_before.py и скрипты). Затем в ветке добавить pipeline_after.py и сделать несколько коммитов (объединение функций очистки, исправление ошибок, оптимизация, обновление requirements.txt):
```
git add src/pipeline_after.py
git commit -m "Рефакторинг: объединены функции очистки, исправлены ошибки"
git push -u origin refactor/quality-gate
```
3. На GitHub открыть Pull Request из refactor/quality-gate в main. В описание вставить таблицу метрик «до/после» и чек-лист (таблица из раздела 2.6.3 отчёта) в виде пунктов `- [x] ...`.
4. Оставить комментарии к строкам кода (вкладка Files changed → значок + рядом со строкой) с пометками [Критично], [Важно], [Замечание] (список замечаний в таблице отчёта). Комментировать можно со второго аккаунта или от себя.
5. Внести правки, закрыть обсуждения, нажать Merge. Скриншоты: git log --oneline --graph --all, страница PR, Files changed, статус Merged.

## Шаг 11. Что прислать мне
metrics_before_*.txt, metrics_after_*.txt, вывод xenon, dup_before.txt, dup_after.txt, profile_*.txt, память, вывод compare.py, audit.txt, ФИО, группу, ФИО руководителя практики. По ним будут написаны разделы с результатами, таблицы, графики, защитный текст и презентация.
