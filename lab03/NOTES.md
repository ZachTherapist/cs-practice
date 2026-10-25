# Лабораторная работа 3. Журнал воркшопа

В этой папке лежит учебный калькулятор `calc.py`. В журнале фиксирую, какие
команды Git выполнял, что они показали и зачем нужны.

## 1. Три состояния проекта

Калькулятор развивался тремя отдельными коммитами:

| Коммит | Сообщение | Что добавлено |
|---|---|---|
| `389c70d` | `Add calculator with addition` | чтение двух чисел и сложение |
| `25a1674` | `Add subtraction to calculator` | функция `subtract()` и вывод разности |
| `198c0f0` | `Add multiplication to calculator` | функция `multiply()` и вывод произведения |

Каждый коммит — это отдельное законченное состояние проекта: по истории видно,
как калькулятор последовательно получал новые операции.

## 2. Сравнение версий и поиск изменений

### `git log --oneline --stat`

```
198c0f0 Add multiplication to calculator
 lab03/calc.py | 6 ++++++
 1 file changed, 6 insertions(+)
25a1674 Add subtraction to calculator
 lab03/calc.py | 6 ++++++
 1 file changed, 6 insertions(+)
389c70d Add calculator with addition
 lab03/calc.py | 16 ++++++++++++++++
 1 file changed, 16 insertions(+)
```

`git log` показывает историю коммитов: хеш, сообщение, автора, дату. Флаг
`--stat` добавляет к каждому коммиту список изменённых файлов и количество
вставленных/удалённых строк. Это обзор истории, а не содержимое правок.

### `git diff HEAD~2 HEAD -- lab03/calc.py`

```
diff --git a/lab03/calc.py b/lab03/calc.py
index 1fd38fb..b452424 100644
--- a/lab03/calc.py
+++ b/lab03/calc.py
@@ -6,10 +6,22 @@ def add(a, b):
     return a + b
 
 
+def subtract(a, b):
+    """Вернуть разность двух чисел."""
+    return a - b
+
+
+def multiply(a, b):
+    """Вернуть произведение двух чисел."""
+    return a * b
+
+
 def main():
     a = float(input("Введите первое число: "))
     b = float(input("Введите второе число: "))
     print(f"{a} + {b} = {add(a, b)}")
+    print(f"{a} - {b} = {subtract(a, b)}")
+    print(f"{a} * {b} = {multiply(a, b)}")
```

`git diff` сравнивает два состояния и показывает только разницу между ними.
Здесь сравниваются коммиты `HEAD~2` (только сложение) и `HEAD` (сложение,
вычитание, умножение). Метаданных коммитов и полной истории `git diff` не
показывает — только патч.

### `git show HEAD~1`

```
commit 25a1674486898e931e2993ccfc940a633d7437f4
Author: Скрипник Игорь <iskripnik@sfedu.ru>
Date:   Sun Oct 25 12:31:21 2026 +0300

    Add subtraction to calculator

diff --git a/lab03/calc.py b/lab03/calc.py
index 1fd38fb..6eb2495 100644
--- a/lab03/calc.py
+++ b/lab03/calc.py
@@ -6,10 +6,16 @@ def add(a, b):
     return a + b
 
 
+def subtract(a, b):
+    """Вернуть разность двух чисел."""
+    return a - b
+
+
 def main():
     a = float(input("Введите первое число: "))
     b = float(input("Введите второе число: "))
     print(f"{a} + {b} = {add(a, b)}")
+    print(f"{a} - {b} = {subtract(a, b)}")
```

`git show` показывает один конкретный объект: для коммита — его метаданные
(хеш, автор, дата, сообщение) и полный патч этого коммита относительно
родителя. В отличие от `git diff`, ему не нужно указывать два состояния, а в
отличие от `git log`, он показывает не список коммитов, а содержимое одного.

Итого:

* `git log` — список коммитов и обзор изменений (`--stat`);
* `git show` — подробности одного коммита вместе с его патчем;
* `git diff` — разница между двумя произвольными состояниями без метаданных.

### `git log -S"def" --oneline -- lab03/calc.py`

```
198c0f0 Add multiplication to calculator
25a1674 Add subtraction to calculator
389c70d Add calculator with addition
```

Флаг `-S` (pickaxe) ищет коммиты, в которых изменилось число вхождений строки
`def` в файле. Каждый из трёх коммитов добавлял новую функцию, поэтому в
результат попали все три. Так можно найти, когда в коде появилась или исчезла
конкретная строка/функция, даже если не помнишь сообщение коммита.

### `git blame lab03/calc.py`

```
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  1) """Простой калькулятор для лабораторной работы 3."""
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  2)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  3)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  4) def add(a, b):
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  5)     """Вернуть сумму двух чисел."""
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  6)     return a + b
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  7)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300  8)
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300  9) def subtract(a, b):
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300 10)     """Вернуть разность двух чисел."""
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300 11)     return a - b
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300 12)
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300 13)
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 14) def multiply(a, b):
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 15)     """Вернуть произведение двух чисел."""
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 16)     return a * b
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 17)
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 18)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 19) def main():
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 20)     a = float(input("Введите первое число: "))
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 21)     b = float(input("Введите второе число: "))
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 22)     print(f"{a} + {b} = {add(a, b)}")
25a16744 (Скрипник Игорь 2026-10-25 12:31:21 +0300 23)     print(f"{a} - {b} = {subtract(a, b)}")
198c0f02 (Скрипник Игорь 2026-10-25 12:31:26 +0300 24)     print(f"{a} * {b} = {multiply(a, b)}")
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 25)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 26)
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 27) if __name__ == "__main__":
389c70d8 (Скрипник Игорь 2026-10-25 12:31:16 +0300 28)     main()
```

`git blame` показывает для каждой строки файла последний коммит, который её
изменил: хеш, автора, дату и номер строки. По выводу видно, что `add()` и
`main()` пришли из первого коммита, `subtract()` — из второго, `multiply()` —
из третьего. Так можно быстро узнать автора и причину появления конкретной
строки.

## 3. Восстановление файла

Сначала испортил `calc.py`: удалил функцию `multiply()` и строку с выводом
произведения, но **не** закоммитил изменение.

### `git status`

```
On branch main
Your branch is ahead of 'origin/main' by 4 commits.
  (use "git push" to publish your local commits)

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   lab03/calc.py

no changes added to commit (use "git add" and/or "git commit -a")
```

`git status` показывает, в какой ветке я нахожусь, какие файлы изменены и
подготовлены ли они к коммиту. Здесь видно, что `lab03/calc.py` изменён, но
изменение не добавлено в индекс.

### `git restore lab03/calc.py`

```
$ git restore lab03/calc.py
$ git status --short
```

После команды `git status --short` ничего не вывел: рабочая копия снова
совпадает с последним коммитом. `git restore` берёт содержимое файла из
индекса (а если в индексе ничего нет — из `HEAD`) и перезаписывает им рабочую
копию. Мои несохранённые правки в `calc.py` при этом пропали. Это удобно,
чтобы быстро отменить порчу файла, но опасно: не закоммиченные изменения
такой командой не восстановить.

### `git restore --source=HEAD~2 lab03/calc.py` и `git diff`

```
$ git restore --source=HEAD~2 lab03/calc.py
$ git diff
diff --git a/lab03/calc.py b/lab03/calc.py
index b452424..6eb2495 100644
--- a/lab03/calc.py
+++ b/lab03/calc.py
@@ -11,17 +11,11 @@ def subtract(a, b):
     return a - b
 
 
-def multiply(a, b):
-    """Вернуть произведение двух чисел."""
-    return a * b
-
-
 def main():
     a = float(input("Введите первое число: "))
     b = float(input("Введите второе число: "))
     print(f"{a} + {b} = {add(a, b)}")
     print(f"{a} - {b} = {subtract(a, b)}")
-    print(f"{a} * {b} = {multiply(a, b)}")
 
 
 if __name__ == "__main__":
```

`git restore --source=HEAD~2` берёт файл не из текущего состояния, а из
указанного коммита — здесь из `HEAD~2` (версия с сложением и вычитанием, но
без умножения) — и записывает его в рабочую папку. Ветка и `HEAD` при этом не
меняются: `git diff` показывает, что в рабочей копии теперь «нет» умножения
по сравнению с последним коммитом. Если бы я закоммитил это состояние, получился
бы новый коммит, отменяющий умножение; но сама история не переписалась.

### `git restore lab03/calc.py`

```
$ git restore lab03/calc.py
$ git status --short
```

Вернул рабочую копию к последнему коммиту (`HEAD`), то есть к версии с
умножением. Итог: `git restore` без `--source` возвращает файл к последнему
закоммиченному состоянию, а `--source=<коммит>` — к содержимому из указанного
коммита. В обоих случаях меняется только рабочая копия, а не история; все
незакоммиченные правки файла теряются.

## 4. Ошибочный коммит и его отмена

Добавил в калькулятор деление без проверки деления на ноль и закоммитил эту
ошибку:

```
$ git commit -am "Add division without zero check"
[main f1dff10] Add division without zero check
 1 file changed, 6 insertions(+)
```

### `git log --oneline` до отмены

```
f1dff10 Add division without zero check
caa717f Document file restoration with git restore
876b8e9 Document history inspection in workshop notes
198c0f0 Add multiplication to calculator
25a1674 Add subtraction to calculator
```

Ошибочный коммит виден в истории: он стал последним коммитом ветки `main`.
Исправлять историю задним числом здесь не нужно — достаточно отменить
изменения новым коммитом.

### `git revert HEAD`

```
$ git revert --no-edit HEAD
[main 742ac17] Revert "Add division without zero check"
 Date: Sun Oct 25 12:32:16 2026 +0300
 1 file changed, 6 deletions(-)
```

### `git log --oneline` после отмены

```
742ac17 Revert "Add division without zero check"
f1dff10 Add division without zero check
caa717f Document file restoration with git restore
876b8e9 Document history inspection in workshop notes
198c0f0 Add multiplication to calculator
25a1674 Add subtraction to calculator
```

`git revert HEAD` создал **новый** коммит `742ac17`, который вносит изменения,
обратные ошибочному коммиту: удаляет функцию `divide()` и строку с выводом
частного. Сам коммит `f1dff10` остался в истории — видно и ошибку, и её
исправление. Это важно для прозрачности: по истории понятно, что произошло.

### Чем это отличается от `git reset --hard`

`git reset --hard HEAD~1` передвинул бы указатель ветки `main` на предыдущий
коммит и удалил бы ошибочный коммит из истории. При этом:

* история переписывается — коммита `f1dff10` в ветке больше нет;
* `--hard` дополнительно стирает незакоммиченные изменения в рабочей папке и
  индексе, их нельзя вернуть обычными командами;
* если ветка уже опубликована (`git push`), локальная история разойдётся с
  удалённой, и понадобится `git push --force`, который может сломать работу
  других людей: у них останутся коммиты, которых больше нет в `main`.

`git revert` историю не переписывает, а добавляет компенсирующий коммит.
Поэтому в опубликованной (общей) ветке безопаснее `revert`: он не требует
force-push и не заставляет коллег пересоздавать локальные ветки. `reset
--hard` уместен только для ещё не опубликованных локальных коммитов, когда
нужно полностью убрать их из истории.

## 5. Тег рабочей версии

После отмены ошибочного коммита калькулятор снова работает: есть сложение,
вычитание и умножение, деления без проверки нуля нет. Это состояние отметил
аннотированным тегом:

```
$ git tag -a v1.0 -m "Рабочая версия калькулятора"
$ git tag
v1.0
$ git show v1.0
tag v1.0
Tagger:     Скрипник Игорь <iskripnik@sfedu.ru>
TaggerDate: Sun Oct 25 12:32:33 2026 +0300

Рабочая версия калькулятора

commit cd3a57fc7cd0728c7489846ae377327281ce7ca3
Author:     Скрипник Игорь <iskripnik@sfedu.ru>
AuthorDate: Sun Oct 25 12:32:29 2026 +0300

    Document revert of erroneous division commit
```

Тег `v1.0` — это постоянное имя для коммита `cd3a57f`. Аннотированный тег
(`-a`) хранит собственные метаданные: автора, дату и сообщение. По тегу можно
через полгода найти точное состояние рабочей версии, даже если ветка `main`
уйдёт далеко вперёд.

Тег отправляется на GitHub отдельно от веток:

```
$ git push origin main
To https://github.com/ZachTherapist/cs-practice
   9fb1c44..cd3a57f  main -> main
$ git push origin v1.0
To https://github.com/ZachTherapist/cs-practice
 * [new tag]         v1.0 -> v1.0
```

### Чем тег отличается от ветки

* **Ветка** — подвижный указатель: при каждом новом коммите в этой ветке она
  автоматически сдвигается на новый коммит. Ветка нужна для продолжения
  работы.
* **Тег** — неподвижный указатель на конкретный коммит. Он не двигается при
  новых коммитах и обозначает фиксированную версию (релиз). Тег нельзя
  «перемотать» обычным коммитом; чтобы перенести тег, его нужно удалить и
  создать заново.
* Ветки по умолчанию передаются при `git push` (или требуют `-u`), а теги
  автоматически **не** отправляются — их публикуют явно: `git push origin
  v1.0` или `git push --tags`.

## 6. Эксперимент в ветке

Рискованную правку — деление с проверкой нуля — сделал не в `main`, а в
отдельной ветке:

```
$ git switch -c experiment
Switched to a new branch 'experiment'
```

В `calc.py` добавил безопасную версию деления:

```python
def divide(a, b):
    """Вернуть частное двух чисел или None при делении на ноль."""
    if b == 0:
        return None
    return a / b
```

и вывод, который обрабатывает `None`:

```python
result = divide(a, b)
if result is None:
    print("Деление на ноль невозможно")
else:
    print(f"{a} / {b} = {result}")
```

Зафиксировал изменение в ветке:

```
$ git commit -am "Add safe division"
[experiment 2d788ab] Add safe division
 1 file changed, 12 insertions(+)
```

Затем вернулся в `main` и влил эксперимент:

```
$ git switch main
Switched to branch 'main'
$ git merge --no-ff experiment -m "Merge branch experiment: add safe division"
Merge made by the 'ort' strategy.
 lab03/calc.py | 12 ++++++++++++
 1 file changed, 12 insertions(+)
```

Флаг `--no-ff` заставляет Git создать отдельный коммит слияния, даже если
ветку можно было бы «дотянуть» fast-forward. Так в истории остаётся видимая
граница эксперимента: видно, что правка делалась в ветке `experiment` и была
влита в `main` отдельным merge-коммитом `1bdd66a`.

После успешного слияния ветка больше не нужна:

```
$ git branch -d experiment
Deleted branch experiment (was 2d788ab)
```

`git branch -d` удаляет только уже влитую ветку; если бы эксперимент не удался
и не был влит, Git не дал бы удалить её этим флагом (нужен был бы `-D`).
Главное: пока работа шла в `experiment`, ветка `main` оставалась нетронутой.
Если бы правка оказалась неудачной, достаточно было бы переключиться на
`main` и удалить ветку — рабочая версия не пострадала бы.

Финальная история после слияния:

```
$ git log --oneline --graph -8
*   1bdd66a Merge branch experiment: add safe division
|\
| * 2d788ab Add safe division
|/
* 3dbb61c Document version tagging in workshop notes
* cd3a57f Document revert of erroneous division commit
* 742ac17 Revert "Add division without zero check"
* f1dff10 Add division without zero check
* caa717f Document file restoration with git restore
* 876b8e9 Document history inspection in workshop notes
```

Результат отправлен на GitHub:

```
$ git push
...
```
