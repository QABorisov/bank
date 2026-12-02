python -m pytest -v src/main/api/tests --alluredir=allure-results --clean-alluredir
allure generate allure-results --single-file --clean --output allure-report
Start-Process "allure-report\index.html"

#.\run_tests.ps1 чтобы запустить автоматически аллюр