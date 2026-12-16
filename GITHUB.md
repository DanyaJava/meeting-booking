# Публикация с реальными PR

Создайте пустой репозиторий GitHub (без README). В распакованной папке уже есть .git.
Чтобы опубликовать именно поэтапную историю, используйте отдельную ветку публикации
и отправьте исходный v1 как main (только в новый пустой репозиторий):

```bash
git remote add origin https://github.com/USERNAME/meeting-booking.git
git push origin v1:refs/heads/main
git push origin feature/tests
```

На GitHub создайте три Issues: 1. Characterization tests; 2. Refactor architecture;
3. Quality gate and E2E. Откройте PR feature/tests → main, в описании Closes #1,
выполните Merge pull request (не squash). Затем отправьте refactor/architecture,
откройте PR в main с Closes #2 и влейте. Аналогично feature/quality-gate с Closes #3.
Если GitHub показывает лишние merge-коммиты, это результат локальной истории;
изменения файлов остаются поэтапными. После проверок и исправлений создайте отдельный
PR с результатами Ruff/Radon и заполненной таблицей. Не выдавайте локальные merge за PR.

Создайте Issue #4 для Vercel, отправьте `git push origin feature/vercel`, откройте
PR feature/vercel → main и выполните merge. Затем импортируйте main в Vercel.
