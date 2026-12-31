# Ovalwood Grocers: order and collect

Customers order online and collect in one of four shops.
Live: https://wehalleindasara.pythonanywhere.com

## Run it on Windows
You need Python 3.12 or newer and Git. Type these in the Command Prompt, one at a time.

1. `git clone https://github.com/wehalleindasara-sketch/ovalwood-click-and-collect.git`
2. `cd ovalwood-click-and-collect`
3. `python -m venv .venv`
4. `.venv\Scripts\activate`
5. `pip install -r requirements-dev.txt`
6. `python -m pytest` (every test must pass)
7. `flask --app ovalwood run`, then open http://127.0.0.1:5000

Press Ctrl+C to stop the app.

## Make a change
1. `git switch main`, then `git pull`, then `git switch -c my-change`
2. Write a test that fails, then the code that makes it pass.
3. Push the branch and open a pull request. Merge only when the check is green.

## Release
Wait until the run on `main` is green. Then, in the Bash console of PythonAnywhere:

    cd ~/ovalwood-click-and-collect
    cp ~/ovalwood.db ~/ovalwood_backup.db
    git log -1 --oneline
    git pull
    touch /var/www/wehalleindasara_pythonanywhere_com_wsgi.py

Write down the commit that `git log` shows. It is your way back.
Then open `/health` and place one test order with a made-up email.

## Go back to the old version
Use the commit you wrote down:

    git checkout OLD_COMMIT
    touch /var/www/wehalleindasara_pythonanywhere_com_wsgi.py

Check `/health` and place one order. When the problem is repaired, run `git switch main` and release again.

## Where to look when something is wrong
- The tests: the Actions page on GitHub
- The live app: the error log on the Web page of PythonAnywhere
- The rules for orders: `ovalwood/orders.py`