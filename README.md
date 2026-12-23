# CI/CD Pipeline using GitHub Actions 🚀

This project demonstrates a basic continuous integration pipeline for a small Python application. GitHub Actions runs a unit test and then starts the application on pushes and pull requests.

## 🔧 Tech Stack
- Python
- Git
- GitHub Actions

## ⚙️ Features
- Automated workflow triggered on push
- YAML-based CI pipeline
- Executes Python script automatically

## ▶️ How it works
The workflow uses a supported Python version, runs the test suite, and checks that the application starts successfully.

Run the checks locally:

```bash
python -m unittest discover -s tests -v
python app.py
```

## 📌 Output
The pipeline runs successfully with a green tick in the Actions tab.
## Author
Gnanesh Kavali
